# SIEM Log Analysis & Threat Detection

## Overview
A beginner cybersecurity project that analyses simulated authentication logs and detects suspicious login patterns.

## Features
- Parses authentication logs
- Counts failed and successful login attempts
- Detects repeated login failures
- Flags successful logins following repeated failures
- Assigns illustrative severity levels
- Generates an incident report

## Technologies
- Python
- Collections (defaultdict)
- File handling
- Log analysis

## Run
python3 siem_analyzer.py

## Disclaimer
Uses fictional training logs and basic educational detection rules. Alerts require further investigation and do not prove an actual attack.
