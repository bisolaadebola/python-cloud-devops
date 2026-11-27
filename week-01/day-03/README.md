# Week 1 – Day 3: Multi-Server Monitoring Automation

## Project Overview

This project demonstrates how Python can automate the monitoring of multiple servers using lists, dictionaries, loops and conditional statements.

The application processes simulated infrastructure metrics and evaluates the health of each server based on CPU utilization, memory utilization, disk utilization and server status.

It also generates a monitoring summary showing the number of healthy, warning and critical servers.

## Learning Objectives

- Understand Python lists and dictionaries.
- Use `for` loops to process multiple servers.
- Use `while` loops to implement retry logic.
- Understand the `break` statement.
- Apply conditional statements to evaluate server health.
- Use logical operators to evaluate multiple infrastructure metrics.
- Implement counters to track infrastructure health.
- Generate automated monitoring summaries.

## Technologies Used

- Python 3
- Visual Studio Code
- Git
- GitHub

## Infrastructure Metrics

The application monitors:

| Metric | Warning Threshold | Critical Threshold |
|---|---:|---:|
| CPU | 70% | 85% |
| Memory | 70% | 85% |
| Disk | 75% | 90% |

These are simulated monitoring thresholds for this learning exercise.

## Server Inventory

The application processes four simulated servers:

- web-server-01
- database-server-01
- app-server-01
- backup-server-01

## Monitoring Features

1. Processes multiple server records using a Python `for` loop.
2. Evaluates server status and resource utilization.
3. Identifies healthy, warning and critical servers.
4. Tracks monitoring results using counters.
5. Generates an infrastructure monitoring summary.
6. Demonstrates connection retry logic using a `while` loop and `break`.

## Connection Retry Exercise

The retry exercise simulates a connection that succeeds on the third attempt.

It demonstrates how Python can repeat an operation and stop when a success condition is reached.

## How to Run

From the repository root:

```bash
python week-01/day-03/multi_server_monitor.py
```

## Key Learning Outcomes

This project demonstrates the use of Python programming fundamentals to automate repetitive infrastructure monitoring tasks.

It establishes a foundation for more advanced automation using Python functions, AWS Boto3 and cloud APIs.

## Screenshots

Execution evidence and monitoring results are available in the `screenshots/` directory.

## Future Improvements

- Refactor monitoring logic into reusable Python functions.
- Add input validation and error handling.
- Retrieve real server metrics.
- Integrate AWS Boto3 to retrieve EC2 instance information.
- Extend monitoring to actual cloud infrastructure.
