
from pathlib import Path
import re

# Project folder
project_folder = Path(__file__).resolve().parent

# Read sample emails
email_file = project_folder / "sample_emails.txt"

with open(email_file, "r", encoding="utf-8") as file:
    email_text = file.read()

# Separate emails
emails = email_text.split("EMAIL ")[1:]

# Suspicious phrases
suspicious_words = [
    "urgent",
    "immediately",
    "suspended",
    "verify your password",
    "send your password",
    "personal details",
    "account will be closed",
    "payment is on hold"
]

# Create report
report = []

report.append("PHISHING EMAIL INVESTIGATION REPORT")
report.append("=" * 40)

print("PHISHING EMAIL INVESTIGATION")
print("=" * 40)

# Investigate each email
for email in emails:

    lines = email.strip().splitlines()
    email_number = lines[0].strip()

    email_lower = email.lower()

    detected_signs = []

    for word in suspicious_words:
        if word in email_lower:
            detected_signs.append(word)

    urls = re.findall(r"https?://\S+", email)

    risk_score = len(detected_signs)

    if risk_score >= 3:
        risk_level = "HIGH"
    elif risk_score >= 1:
        risk_level = "MEDIUM"
    else:
        risk_level = "LOW"

    # Build current email results
    email_results = []

    email_results.append(f"\nInvestigating Email {email_number}")
    email_results.append("-" * 40)
    email_results.append("Suspicious signs:")

    if detected_signs:
        for sign in detected_signs:
            email_results.append(f"- Found: {sign}")
    else:
        email_results.append("- No suspicious keywords found")

    email_results.append("\nURLs found:")

    if urls:
        for url in urls:
            email_results.append(f"- {url}")
    else:
        email_results.append("- No URLs found")

    email_results.append(f"\nRisk score: {risk_score}")
    email_results.append(f"Risk level: {risk_level}")
    email_results.append("Investigation complete.")

    # Display current email results
    print("\n".join(email_results))

    # Add results to saved report
    report.extend(email_results)

# Save report
report_file = project_folder / "phishing_report.txt"

with open(report_file, "w", encoding="utf-8") as file:
    file.write("\n".join(report))

print("\n" + "=" * 40)
print("Investigation report saved:")
print(report_file)
