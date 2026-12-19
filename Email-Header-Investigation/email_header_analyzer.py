
import re

print("=" * 55)
print("       EMAIL HEADER INVESTIGATION TOOL")
print("=" * 55)

# Read the sample email header
with open("sample_headers.txt", "r") as file:
    email_data = file.read()

# Extract header information
def extract_header(pattern, data):
    match = re.search(pattern, data, re.IGNORECASE | re.MULTILINE)
    if match:
        return match.group(1).strip()
    return "Not found"

sender = extract_header(r"^From:\s*(.+)", email_data)
recipient = extract_header(r"^To:\s*(.+)", email_data)
subject = extract_header(r"^Subject:\s*(.+)", email_data)
return_path = extract_header(r"^Return-Path:\s*<?([^>\n]+)", email_data)
reply_to = extract_header(r"^Reply-To:\s*<?([^>\n]+)", email_data)

# Extract authentication results
spf = extract_header(r"\bspf=(\w+)", email_data)
dkim = extract_header(r"\bdkim=(\w+)", email_data)
dmarc = extract_header(r"\bdmarc=(\w+)", email_data)

# Extract IP address from Received header
ip = extract_header(
    r"^Received:.*?\((\d{1,3}(?:\.\d{1,3}){3})\)",
    email_data
)

# Display investigation results
print("\nEMAIL DETAILS")
print("-" * 55)
print("Sender:", sender)
print("Recipient:", recipient)
print("Subject:", subject)
print("Return Path:", return_path)
print("Reply To:", reply_to)
print("IP Address:", ip)

print("\nEMAIL AUTHENTICATION")
print("-" * 55)
print("SPF:", spf)
print("DKIM:", dkim)
print("DMARC:", dmarc)

# Basic warning checks
warnings = []

if return_path.lower() != reply_to.lower():
    warnings.append("Return-Path and Reply-To addresses are different.")

if spf.lower() == "fail":
    warnings.append("SPF authentication failed.")

if dkim.lower() == "none":
    warnings.append("No DKIM signature was reported.")

if dmarc.lower() == "fail":
    warnings.append("DMARC authentication failed.")

print("\nINVESTIGATION FINDINGS")
print("-" * 55)

if warnings:
    for warning in warnings:
        print("[WARNING]", warning)
else:
    print("No obvious warning detected by these basic checks.")

print("\nOverall assessment: SUSPICIOUS")
print("This is an educational assessment, not proof of malicious activity.")

# Save report
with open("email_investigation_report.txt", "w") as report:
    report.write("EMAIL HEADER INVESTIGATION REPORT\n")
    report.write("=" * 45 + "\n")
    report.write(f"Sender: {sender}\n")
    report.write(f"Recipient: {recipient}\n")
    report.write(f"Subject: {subject}\n")
    report.write(f"Return Path: {return_path}\n")
    report.write(f"Reply To: {reply_to}\n")
    report.write(f"IP Address: {ip}\n")
    report.write(f"SPF: {spf}\n")
    report.write(f"DKIM: {dkim}\n")
    report.write(f"DMARC: {dmarc}\n\n")

    for warning in warnings:
        report.write("[WARNING] " + warning + "\n")

print("\nReport saved: email_investigation_report.txt")
