
import csv
from collections import Counter
from datetime import datetime

INPUT_FILE = "security_events.csv"
REPORT_FILE = "soc_incident_report.txt"

failed_logins = Counter()
successful_logins = []
alerts = []

print("=" * 50)
print("SOC ALERT TRIAGE SYSTEM")
print("=" * 50)

# Read security events
with open(INPUT_FILE, "r", newline="") as file:
    reader = csv.DictReader(file)

    for event in reader:
        username = event["username"]
        source_ip = event["source_ip"]
        event_type = event["event_type"]
        status = event["status"]

        if event_type == "login" and status == "failed":
            failed_logins[source_ip] += 1

        elif event_type == "login" and status == "success":
            successful_logins.append({
                "username": username,
                "ip": source_ip
            })

# Detect repeated failed login attempts
for ip, count in failed_logins.items():
    if count >= 5:
        severity = "HIGH"
        description = "Possible brute-force login activity"
    elif count >= 3:
        severity = "MEDIUM"
        description = "Repeated failed login attempts"
    else:
        continue

    alerts.append({
        "ip": ip,
        "attempts": count,
        "severity": severity,
        "description": description
    })

# Detect successful login after repeated failures
for login in successful_logins:
    ip = login["ip"]

    if failed_logins[ip] >= 3:
        alerts.append({
            "ip": ip,
            "attempts": failed_logins[ip],
            "severity": "CRITICAL",
            "description": "Successful login from an IP with repeated failed login attempts"
        })

# Generate report
report = [
    "SOC INCIDENT INVESTIGATION REPORT",
    "=" * 45,
    f"Generated: {datetime.now()}",
    ""
]

if alerts:
    for alert in alerts:
        report.append(f"Source IP: {alert['ip']}")
        report.append(f"Failed attempts: {alert['attempts']}")
        report.append(f"Severity: {alert['severity']}")
        report.append(f"Finding: {alert['description']}")
        report.append("-" * 45)
else:
    report.append("No suspicious login activity detected.")

for line in report:
    print(line)

with open(REPORT_FILE, "w") as file:
    file.write("\n".join(report))

print(f"\nReport saved to: {REPORT_FILE}")
