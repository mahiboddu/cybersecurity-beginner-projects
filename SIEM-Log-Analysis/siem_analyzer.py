from collections import defaultdict

failed_attempts = defaultdict(int)
successful_logins = defaultdict(int)

with open("security.log", "r") as file:
    logs = file.readlines()

for line in logs:
    parts = line.strip().split("|")

    if len(parts) != 4:
        continue

    source_ip = parts[1].split("=")[1].strip()
    event = parts[3].split("=")[1].strip()

    if event == "FAILED_LOGIN":
        failed_attempts[source_ip] += 1
    elif event == "SUCCESS_LOGIN":
        successful_logins[source_ip] += 1

report = []

print("\nSIEM SECURITY ANALYSIS")
print("=" * 50)

for ip, count in failed_attempts.items():
    if count >= 5 and successful_logins[ip] > 0:
        severity = "CRITICAL"
        message = "Repeated failures followed by successful login"
    elif count >= 5:
        severity = "HIGH"
        message = "Possible brute-force activity"
    elif count >= 3:
        severity = "MEDIUM"
        message = "Multiple failed login attempts"
    else:
        severity = "LOW"
        message = "Low number of failed login attempts"

    result = (
        f"IP: {ip} | Failed: {count} | "
        f"Successful: {successful_logins[ip]} | "
        f"Severity: {severity} | {message}"
    )

    print(result)
    report.append(result)

with open("siem_incident_report.txt", "w") as file:
    file.write("SIEM INCIDENT REPORT\n")
    file.write("=" * 50 + "\n")
    file.write("\n".join(report))

print("\nAnalysis completed.")
print("Report saved: siem_incident_report.txt")
