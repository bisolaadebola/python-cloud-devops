# Week 3 – Day 4: Python Command-Line Server Manager

## Project Overview

Built a Python command-line server health monitoring tool using argparse. The application accepts server names, CPU usage and memory usage as command-line arguments and evaluates server health.

## Technologies
- Python 3
- argparse
- Command-line automation

## Features
- Accepts server names as arguments.
- Accepts CPU and memory usage values.
- Validates input ranges.
- Classifies servers as HEALTHY, WARNING or CRITICAL.
- Displays a server health report.
- Handles missing and invalid arguments.

## How to Run

```bash
py week-03/day-04/server_manager.py --server web-server-01 --cpu 45 --memory 50
```

## DevOps Relevance

Command-line automation allows DevOps engineers to build reusable tools for server monitoring, deployment configuration, infrastructure management and operational troubleshooting.

## Learning Outcomes

Practised command-line argument parsing, input validation, conditional logic and reusable Python automation without installing external packages.