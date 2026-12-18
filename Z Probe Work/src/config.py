from dataclasses import dataclass
import socket
import requests

@dataclass
class ProbeConfig:
    tool_offsets: list[float]
    probe_offsets: list[float]

    X_range: tuple[float, float]
    U_range: tuple[float, float]
    X_speed: float
    U_steps: int

    probe_limits: tuple[float, float]
    probe_cutoff: float

    z_start: float
    z_min: float
    z_step: float

@dataclass
class PrinterConnections:
    telnet: socket.socket
    http: requests.Session
