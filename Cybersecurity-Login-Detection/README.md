# Python Security Log Analyzer

## Project Overview
A beginner-friendly Python cybersecurity project that analyzes simulated Linux authentication logs to identify repeated failed login attempts and potentially suspicious IP addresses.

## Objectives
- Read and analyze authentication log files.
- Identify failed login attempts.
- Count login attempts by IP address.
- Flag IP addresses with repeated failures.
- Generate a security report.

## Technologies Used
- Python 3
- File handling
- String processing
- Basic data analysis

## How to Run

1. Make sure Python 3 is installed.
2. Open Terminal in this project folder.
3. Run:

```bash
python3 login_detector.py
```

## Example Finding

The sample log contains an IP address with five failed login attempts. The script flags it for further investigation.

## What I Learned
- How authentication logs help security analysts.
- How to identify repeated failed login attempts.
- How to use Python to automate basic security monitoring.
- How to generate a simple security report.

## Disclaimer
This project uses simulated log data for educational purposes. It is not a production security monitoring tool.
## Project Screenshot

![Security Log Analyzer Output](screenshots/security-log-analysis.png)
