import warnings
import numpy as np
import matplotlib.pyplot as plt

from config import ProbeConfig, PrinterConnections
from utils import SendGcode, GetValues, WaitForStableProbe, GetBestFit


def CalibrateProbe(connections:PrinterConnections, mandrel_y:float, config:ProbeConfig, http_url:str, debug:bool=False) -> tuple[float, float]:
    """
    In-place linear fit calibration of the analog Z probe

    Args:
        - connections:  PrinterConnections class holding telnet and HTTP connections to printer
        - mandrel_y:    Y position of mandrel used for calibration in the tool 0 frame [mm]
        - config:       ProbeConfig type with its values
        - http_url:     URL for HTTP connection to Duet, generally f"http://{DUET_IP}/rr_model"
        - debug:        True for debug information

    Returns:
        - a, b: fits to the relationship Z = a*probe + b
    """

    # -----------------------------------------------------
    # SETUP
    # -----------------------------------------------------
    mandrel_x = 0 # what X value to calibrate at, 0 is good because it's consistent between prints

    tool_offsets = config.tool_offsets
    probe_offsets = config.probe_offsets
    probe_limits = config.probe_limits
    probe_cutoff = config.probe_cutoff

    z_start = config.z_start
    z_min = config.z_min
    z_step = config.z_step

    telnet = connections.telnet
    http = connections.http


    # -----------------------------------------------------
    # MOVE TO CALIBRATION LOCATION
    # -----------------------------------------------------
    Gcode = [
        "T0",
        "G1 F6000",
        "G1 Z10",
        f"G1 X{mandrel_x + probe_offsets[0]:.4f} Y{mandrel_y + probe_offsets[1]:.4f} U0",
        "M400"]
    SendGcode(telnet,Gcode)


    # -----------------------------------------------------
    # SINGLE POINT PROBE TO UPDATE MACHINE Z0
    # -----------------------------------------------------
    SendGcode(telnet,f"G30 P0 X{mandrel_x:.4f} Y{mandrel_y:.4f} Z-9999")
    SendGcode(telnet,[f"G1 Z{z_start:.4f}","M400"])


    # -----------------------------------------------------
    # PROBE AND COLLECT DATA
    # -----------------------------------------------------
    calib_points = []
    Z_target = z_start - z_step

    try:
        probe_val = 0
        while probe_val < probe_cutoff and Z_target > z_min:

            WaitForStableProbe(http, http_url)

            # Get the reported Z position in the tool 0 frame
            _, _, Z_pos, _, probe_val = GetValues(http, http_url)
            Z_pos = Z_pos + tool_offsets[2]
            
            # Debug output
            if debug:
                print(
                    f"\rZ = {Z_pos:8.4f} mm | "
                    f"Probe = {probe_val:7.2f}",
                    end="",
                    flush=True)

            calib_points.append((Z_pos, probe_val))

            # Move down one increment
            Z_target = max(Z_target + z_step, z_min)
            SendGcode(telnet, [f"G1 Z{Z_target:.4f} F600","M400"])


        if probe_val < probe_cutoff:
            warnings.warn(message="max probing depth reached before cutoff value")

    finally:
        if debug:
            print() # ensure subsequent output starts on a new line

        # Retract even if calibration fails
        SendGcode(telnet, "G1 Z10 F6000")


    # -----------------------------------------------------
    # REMOVE POINTS OUTSIDE OF SENSOR RANGE
    # -----------------------------------------------------
    lower_limit, upper_limit = probe_limits

    calib_points = [
        (Z, probe)
        for Z, probe in calib_points
        if lower_limit <= probe <= upper_limit]

    if len(calib_points) < 2:
        raise ValueError(
            "Insufficient calibration points within probe_limits. "
            "Check the probe range and calibration motion.")


    # -----------------------------------------------------
    # GET BEST FIT COEFFICIENTS
    # -----------------------------------------------------
    a, b = GetBestFit(calib_points)

    if debug:
        print("\nProbe calibration results:")
        print(f"  a = {a:.8f}")
        print(f"  b = {b:.8f}")
        print(f"  Z = {a:.8f} * probe + {b:.8f}")
        print(f"  Calibration points used: {len(calib_points)}")


    # -----------------------------------------------------
    # PLOT CALIBRATION DATA AND BEST FIT LINE
    # -----------------------------------------------------
    if debug:
        Z_values = np.array([point[0] for point in calib_points])
        probe_values = np.array([point[1] for point in calib_points])

        # Generate fitted line
        probe_fit = np.linspace(
            min(probe_values),
            max(probe_values),
            200
        )
        Z_fit = a * probe_fit + b

        plt.figure(figsize=(9, 6))

        plt.scatter(
            probe_values,
            Z_values,
            label="Calibration measurements",
            marker="o"
        )

        plt.plot(
            probe_fit,
            Z_fit,
            label=f"Best fit: Z = {a:.6f}P + {b:.6f}"
        )

        plt.xlabel("Probe Signal [0-1000]")
        plt.ylabel("Z Height [mm]")
        plt.title("Analog Z Probe Calibration")
        plt.grid(True)
        plt.legend()
        plt.tight_layout()
        plt.show()


    return a, b
