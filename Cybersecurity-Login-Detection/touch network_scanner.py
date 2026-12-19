
import socket
from datetime import datetime

# Scan your own computer only
target = "127.0.0.1"

# Common ports to investigate
ports = [22, 80, 443, 3306, 5432, 8080]

print("=" * 45)
print("       NETWORK SECURITY SCANNER")
print("=" * 45)

print(f"Target: {target}")
print(f"Scan started: {datetime.now()}")
print("-" * 45)

open_ports = []

for port in ports:
    client = socket.socket(
        socket.AF_INET,
        socket.SOCK_STREAM
    )

    client.settimeout(1)

    result = client.connect_ex((target, port))

    if result == 0:
        print(f"[OPEN] Port {port}")
        open_ports.append(port)
    else:
        print(f"[CLOSED/FILTERED] Port {port}")

    client.close()

print("-" * 45)
print("SCAN SUMMARY")
print(f"Total ports checked: {len(ports)}")
print(f"Open ports found: {len(open_ports)}")

# Save the results
with open("network_report.txt", "w") as report:
    report.write("NETWORK SECURITY SCAN REPORT\n")
    report.write(f"Target: {target}\n")
    report.write(f"Date: {datetime.now()}\n")
    report.write(f"Open ports: {open_ports}\n")

print("\nReport saved: network_report.txt")
