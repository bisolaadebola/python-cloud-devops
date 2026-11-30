# Week 1 – Day 5: Python Application Log Analyzer

## Project Overview

A Python automation script that reads application log files, identifies different log levels and generates an automated analysis summary.

## Learning Objectives

- Read files using Python `open()`.
- Safely manage files using `with`.
- Process log entries using `for` loops.
- Identify ERROR, WARNING, INFO and CRITICAL messages.
- Count log entries automatically.
- Handle missing files using `try/except`.

## Technologies

- Python 3
- Visual Studio Code
- Git and GitHub

## Log Levels

| Level | Description |
|---|---|
| INFO | Normal application activity |
| WARNING | Something requires attention |
| ERROR | An operation has failed |
| CRITICAL | A serious application or service issue |

## Expected Analysis Results

| Log Level | Count |
|---|---:|
| INFO | 5 |
| WARNING | 2 |
| ERROR | 3 |
| CRITICAL | 2 |
| Total | 12 |

## How to Run

From the repository root:

```bash
python week-01/day-05/log_analyzer.py
```

## Key Learning Outcome

This project demonstrates how Python can automate basic log monitoring, identify application errors and produce useful reports.

These skills are foundational for DevOps troubleshooting, application monitoring and production support.

## Future Improvements

- Read larger log files.
- Generate CSV reports.
- Add timestamps to monitoring reports.
- Integrate with AWS CloudWatch.
