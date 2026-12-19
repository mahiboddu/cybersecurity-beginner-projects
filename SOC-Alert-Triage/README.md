# SOC Alert Triage & Incident Investigation

## Project Overview
A Python-based SOC simulation that analyzes security events and identifies potentially suspicious login activity.

## Detection Rules
- Detects repeated failed login attempts.
- Flags possible brute-force activity.
- Detects successful logins from IP addresses associated with repeated failures.
- Assigns HIGH and CRITICAL alert levels.
- Generates an incident investigation report.

## Technologies
- Python 3
- CSV data analysis
- Collections (Counter)
- File handling

## How to Run

```bash
python3 soc_analyzer.py
```

## Test Results
The simulated dataset produced:
- HIGH alert: Five failed login attempts.
- CRITICAL alert: Successful login from the same IP after repeated failures.

## Learning Outcomes
- Understanding SOC alert triage.
- Investigating authentication events.
- Identifying suspicious login patterns.
- Generating security incident reports.

## Disclaimer
Educational simulation using fictional security events. Alert severity is based on simple demonstration rules and does not prove a real security incident.