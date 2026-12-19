
import re
from collections import Counter
from datetime import datetime

log_file = "sample_auth.log"
failed_attempts = Counter()

with open(log_file, "r") as file:
    for line in file:
        if "Failed password" in line:
            match = re.search(
                r"from (\d+\.\d+\.\d+\.\d+)", line
            )

            if match:
                ip = match.group(1)
                failed_attempts[ip] += 1

report = []

report.append("CYBERSECURITY ANALYSIS REPORT")
report.append(f"Generated: {datetime.now()}")
report.append("-" * 40)

for ip, count in failed_attempts.items():
    report.append(
        f"IP: {ip} | Failed attempts: {count}"
    )

    if count >= 5:
        report.append("ALERT: Suspicious activity detected!")

with open("security_report.txt", "w") as file:
    file.write("\n".join(report))

print("\n".join(report))
print("\nReport saved successfully!")
