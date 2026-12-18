import warnings
import time
from collections import deque
import numpy as np


def SendGcode(telnet, gcode) -> None:
    """
    Send one or more G-code commands through the Duet Telnet connection
    
    Args:
        - telnet:   a socket object holding the telnet connection
        - gcode:    a string or list of strings, where each line is a line of G-code to send

    Returns:
        - None
    """

    if isinstance(gcode, str):
        commands = [gcode]
    else:
        commands = list(gcode)


    reader = telnet.makefile("r", encoding="utf-8", errors="replace")

    try:
        for command in commands:
            command = command.strip()

            if not command:
                continue

            telnet.sendall((command + "\n").encode("utf-8"))

            # Read until the Duet acknowledges the command.
            while True:
                response = reader.readline()

                if response == "":
                    raise ConnectionError("Telnet connection closed while waiting for response.")

                response = response.strip()

                if response.lower() == "ok":
                    break

                if response.lower().startswith("error"):
                    raise RuntimeError(f"Duet returned an error for '{command}': {response}")

    finally:
        reader.close()


def GetValues(http, http_url) -> tuple[float,float,float,float,float]:
    """
    Retrieve the current X, Y, Z, U machine positions and probe value.
    
    Args:
        - http:     a requests.session object for HTTP connection
        - http_url: URL for HTTP connection to Duet, generally f"http://{DUET_IP}/rr_model"

    Returns:
        - Xpos, Ypos, Zpos, Upos, probe_val
    """
    
    http_flags = "fd4"  # "f" requests frequently-updated values, "d4" requests a depth of 4 through Duet's object structure

    response = http.get(http_url, params={"flags": http_flags}, timeout=2)
    response.raise_for_status()

    data = response.json()["result"]

    axes = data["move"]["axes"]

    Xpos = float(axes[0]["machinePosition"])    # machine frame in mm
    Ypos = float(axes[1]["machinePosition"])
    Zpos = float(axes[2]["machinePosition"])
    Upos = float(axes[3]["machinePosition"])

    probe_val = float(data["sensors"]["probes"][0]["value"][0]) # in arbitrary 0-1000 units

    return Xpos, Ypos, Zpos, Upos, probe_val


def WaitForStableProbe(http, http_url, tolerance=2, window_cycles=5, timeout=10) -> None:
    """
    Wait until the probe reading does not change by more than `tolerance` in `window_cycles` HTTP requests.
    
    Args:
        - http:             a requests.session object for HTTP connection
        - http_url:         URL for HTTP connection to Duet, generally f"http://{DUET_IP}/rr_model"
        - tolerance:        P2P allowable window for sensor noise for 'stable' reading, in arbitrary 0-1000 units
        - window_cycles:    number of HTTP requests that must all fall within `tolerance` bounds in a row
        - timeout:          number of seconds to wait for stable reading

    Returns:
        - None
    """

    start_time = time.monotonic()

    # Fill window
    window = deque(maxlen=window_cycles)
    for i in range(window_cycles):
        _, _, _, _, probe_val = GetValues(http, http_url)
        window.append(probe_val)

    # Wait for stability
    while True:

        if (max(window) - min(window)) <= tolerance:
            return
        
        if time.monotonic() - start_time > timeout:
            raise TimeoutError("Probe reading did not stabilize within the timeout.")

        _, _, _, _, probe_val = GetValues(http, http_url)

        window.append(probe_val)


def GetBestFit(calib_points):
    """
    Get linear least-squares fit parameters for Z probe calibration

    Args:
        - calib_points: a list of tuples (Z_pos, probe_val)

    Returns:
        - a, b: fits to the relationship Z = a*probe + b
    """

    if len(calib_points) < 2:
        raise ValueError("At least two calibration points are required.")

    Z_values = np.array(
        [point[0] for point in calib_points],
        dtype=float)

    probe_values = np.array(
        [point[1] for point in calib_points],
        dtype=float)

    if np.unique(probe_values).size < 2:
        raise ValueError("Calibration points must contain at least two distinct probe values.")

    a, b = np.polyfit(probe_values, Z_values, 1)

    return float(a), float(b)
