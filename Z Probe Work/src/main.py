from dataclasses import dataclass
import requests
import socket
import numpy as np
import matplotlib.pyplot as plt

from config import ProbeConfig, PrinterConnections
from calibrate_probe import CalibrateProbe
from get_probed_mesh import ProbeMesh

# TODO
# - Get tool and probe offsets from Duet board rather than hard-coding them

# ---------------------------------------------------------
# SHARED PRINTER / PROJECT CONSTANTS
# ---------------------------------------------------------
debug = True

DUET_IP = "192.168.2.14"
TELNET_PORT = 23

mandrel_y_values = [0,24,48,72, # in the tool 0 frame, the Y pos of each mandrel's centerline [mm]
                    96,120,144,
                    168,192,216,
                    240,264] 

probing_config = ProbeConfig(
    tool_offsets= [-100.55, -65.70, 0.432],     # [X,Y,Z] difference between the machine frame and the tool 0 frame [mm]
    probe_offsets= [0.64   , -38.9, -3.5218],   # [X,Y,Z] difference between the tool 0 frame and the probe [mm]
    X_range= (-30, 375),                        # [Xmin, Xmax] in tool 0 frame to sweep across during scan probing [mm]
    U_range= (-9.975, 9.975),                   # [Umin, Umax] in tool 0 frame to sweep across during scan probing [mm]
    X_speed= 5000,                              # speed to sweel the X axis in mm/min
    U_steps = 10,                               # number of theta values to probe between the range limits
    probe_limits= (200, 850),                   # range of valid probe values in arbitrary 0-1000 units (mapped from 3.3-0V)
    probe_cutoff= 880,                          # probe value at which to stop calibration move (must be >= upper probe limit)
    z_start= -2.2,                              # starting Z position for calibration move in tool 0 frame [mm]
    z_min= -5.0,                                # minimum Z position for calibration move in tool 0 frame [mm]
                                                    # this is a fail-safe in case probe_cutoff isn't triggered
    z_step= -0.05                               # step size for calibration move [mm]
)

# ---------------------------------------------------------
# CONNECTION SETUP
# ---------------------------------------------------------
# HTTP object model settings
HTTP_URL = f"http://{DUET_IP}/rr_model"


def SetupConnections() -> PrinterConnections:
    """Connect to the Duet over Telnet and HTTP."""

    # Telnet connection
    telnet = socket.create_connection(
        (DUET_IP, TELNET_PORT),
        timeout=5
    )
    telnet.settimeout(10)

    # HTTP session
    http = requests.Session()

    return PrinterConnections(
        telnet=telnet,
        http=http
    )


# ---------------------------------------------------------
# MAIN SCRIPT
# ---------------------------------------------------------
def main():
    connections = SetupConnections()

    try:
        a, b = CalibrateProbe(
            connections=connections,
            mandrel_y=mandrel_y_values[6],
            config=probing_config,
            http_url=HTTP_URL,
            debug=debug)

        mesh_points = ProbeMesh(connections=connections,
                                mandrel_y=mandrel_y_values[6],
                                config=probing_config,
                                calib_params=(a,b),
                                http_url=HTTP_URL,
                                debug=debug)
        
    finally:
        connections.telnet.close()
        connections.http.close()


if __name__ == "__main__":
    main()

