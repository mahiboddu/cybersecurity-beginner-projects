
import socket
from datetime import datetime
from pathlib import Path

target = "127.0.0.1"

# Common ports and their usual services
services = {
    22: "SSH",
    80: "HTTP",
    443: "HTTPS",
    3306: "MySQL",
    5432: "PostgreSQL",
    8080: "HTTP Alternative"
}

open_ports = []
report = []

report.append("NETWORK SECURITY SCAN REPORT")
report.append(f"Target: {target}")
report.append(f"Date: {datetime.now()}")
report.append("-" * 45)

print("NETWORK SECURITY SCANNER")
print("-" * 45)

for port, service in services.items():

    client = socket.socket(
        socket.AF_INET,
        socket.SOCK_STREAM
    )

    client.settimeout(1)

    result = client.connect_ex((target, port))

    if result == 0:
        message = f"[OPEN] Port {port} - {service}"
        open_ports.append(port)
    else:
        message = f"[CLOSED/FILTERED] Port {port} - {service}"

    print(message)
    report.append(message)

    client.close()

report.append("-" * 45)
report.append(f"Total ports checked: {len(services)}")
report.append(f"Open ports found: {len(open_ports)}")

report_path = Path(__file__).resolve().parent / "network_report.txt"

with open(report_path, "w") as file:
    file.write("\n".join(report))

print("-" * 45)
print(f"Open ports found: {len(open_ports)}")
print(f"Report saved: {report_path}")
