import warnings
import numpy as np
import matplotlib.pyplot as plt
from collections import defaultdict

from config import ProbeConfig, PrinterConnections
from utils import SendGcode, GetValues, WaitForStableProbe, GetBestFit


def ProbeMesh(connections:PrinterConnections, mandrel_y:float, config:ProbeConfig, calib_params:tuple[float,float], http_url:str, debug:bool=False) -> list[tuple[float,float,float]]:
    """
    In-place linear fit calibration of the analog Z probe

    Args:
        - connections:  PrinterConnections class holding telnet and HTTP connections to printer
        - mandrel_y:    Y position of mandrel used for calibration in the tool 0 frame [mm]
        - config:       ProbeConfig type with its values
        - calib_params: (a,b) for Z probe calibration fitting the relationship Z = a*probe + b
        - http_url:     URL for HTTP connection to Duet, generally f"http://{DUET_IP}/rr_model"
        - debug:        True for debug information

    Returns:
        - mesh_points:  a list of (X,U,Z) pairs
    """


    # -----------------------------------------------------
    # SETUP
    # -----------------------------------------------------
    a, b = calib_params

    X_range = config.X_range
    X_speed = config.X_speed
    U_range = config.U_range
    U_steps = config.U_steps

    tool_offsets = config.tool_offsets
    probe_offsets = config.probe_offsets
    probe_limits = config.probe_limits

    z_start = config.z_start
    z_min = config.z_min
    z_step = config.z_step

    telnet = connections.telnet
    http = connections.http

    neutral_x = X_range[0] + (X_range[1] - X_range[0])*0.25 # the X position that generally corresponds to the middle Z value across the whole mandrel
                                                                # 1/4 down the length of the mandrel, as it tends to be bent in a "U" shape


    # -----------------------------------------------------
    # FIND CENTRAL PROBING Z POSITION
    # -----------------------------------------------------
    Gcode = [
        "T0",
        "G1 F6000",
        "G1 Z10",
        f"G1 X{neutral_x + probe_offsets[0]:.4f} Y{mandrel_y + probe_offsets[1]:.4f} U0",
        "M400"]
    SendGcode(telnet,Gcode)

    Z_target = z_start -  z_step
    Z_low = None
    Z_high = None
    probe_val = 0
    while Z_target > z_min:

        WaitForStableProbe(http, http_url)

        # Get the reported Z position in the tool 0 frame
        _, _, Z_pos, _, probe_val = GetValues(http, http_url)
        Z_pos = Z_pos + tool_offsets[2]

        if probe_val >= probe_limits[0] and Z_low is None:
            Z_low = Z_pos

        if probe_val >= probe_limits[1] and Z_high is None:
            Z_high = Z_pos
            break

        # Move down one increment
        Z_target = max(Z_target + z_step, z_min)
        SendGcode(telnet, [f"G1 Z{Z_target:.4f} F600","M400"])

    if Z_low is None or Z_high is None:
                raise TypeError("Failed to find Z midpoint in range for scanning")

    Z_scan = (Z_low + Z_high)/2

    if debug:
        print(f"Lower threshold Z: {Z_low:.4f} mm")
        print(f"Upper threshold Z: {Z_high:.4f} mm")
        print(f"Selected scan Z:   {Z_scan:.4f} mm")


    # -----------------------------------------------------
    # SCAN AND RECORD POINTS
    # -----------------------------------------------------
    theta_vals = np.linspace(U_range[0], U_range[1], num=U_steps)
    side = False
    mesh_data = []
    X_tol = 2       # once we've gotten this close to the end we're traveling to, stop recording

    try:
        for i in range(U_steps):
            # Set X and theta
            Gcode = [
                f"G1 X{X_range[int(side)]:.4f} Z{Z_scan:.4f} U{theta_vals[i]:.4f} F6000",
                "M400"]
            SendGcode(telnet,Gcode)

            # Begin move to opposite end of mandrel
            SendGcode(telnet,f"G1 X{X_range[int(not side)]:.4f} F{X_speed:.4f}")

            # Record data
            X_pos = X_range[int(side)]
            X_pos = X_pos + tool_offsets[0]
            while True:
                # Break loop when reached end of travel
                if side:
                     if X_pos < X_range[0] + X_tol:
                          break
                else:
                     if X_pos > X_range[1] - X_tol:
                          break
                     
                # Get the reported positions in the tool 0 frame
                X_pos, _, _, U_pos, probe_val = GetValues(http, http_url)
                X_pos = X_pos + tool_offsets[0]

                if probe_limits[0] <= probe_val <= probe_limits[1]:
                    mesh_data.append((X_pos-probe_offsets[0],U_pos,probe_val))  # only record if we're in the "good" probe range

            if debug:
                print(
                    f"\rScan line {i + 1}/{U_steps} complete",
                    end="",
                    flush=True)

            # Go back the other way next cycle
            side = not side

    finally:
        if debug:
            print()

        # Retract even if calibration fails
        SendGcode(telnet, "G1 Z10 F6000")


    # -----------------------------------------------------
    # REDUCE DUPLICATE X,U POINTS
    # -----------------------------------------------------
    # Round coordinates to group repeated readings that differ
    # only by insignificant floating-point precision.
    coordinate_precision = 3

    grouped_data = defaultdict(list)

    for X, U, probe in mesh_data:
        key = (
            round(X, coordinate_precision),
            round(U, coordinate_precision)
        )

        grouped_data[key].append(probe)

    reduced_data = [
        (X, U, float(np.mean(probes)))
        for (X, U), probes in grouped_data.items()]


    # -----------------------------------------------------
    # CONVERT PROBE SIGNAL TO Z ERROR
    # -----------------------------------------------------
    # Convert to Z height
    mesh_points = [
        (X, U, a * probe + b)
        for X, U, probe in reduced_data]

    # Convert to Z error
    mesh_points = [
         (X,U,probe_offsets[2]-Z)
         for X, U, Z in mesh_points]


    # -----------------------------------------------------
    # DEBUG PLOT
    # -----------------------------------------------------
    if debug:
        mesh_array = np.array(mesh_points)

        fig = plt.figure(figsize=(10, 8))
        ax = fig.add_subplot(111, projection="3d")

        ax.scatter(
            mesh_array[:, 0],
            mesh_array[:, 1],
            mesh_array[:, 2],
            label="Measured mesh points")

        ax.set_xlabel("X [mm]")
        ax.set_ylabel("U [mm]")
        ax.set_zlabel("Z Error (Z0 - Measured) [mm]")
        ax.set_title("Mandrel Probe Mesh")
        ax.legend()

        plt.tight_layout()
        plt.show()

    return mesh_points