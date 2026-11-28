# Week 1 – Day 4: Python Functions for DevOps Automation

## Project Overview

This project demonstrates how Python functions can be used to build reusable server monitoring automation.

The application evaluates multiple servers using a reusable health-check function and a Python for loop.

## Learning Objectives

- Create reusable Python functions using `def`.
- Understand function parameters and arguments.
- Use `return` to send results back to the calling code.
- Combine functions with lists and dictionaries.
- Use for loops to process multiple server records.
- Apply conditional statements to evaluate server health.

## Technologies Used

- Python 3
- Visual Studio Code
- Git
- GitHub

## Monitoring Logic

The application evaluates server health using the following conditions:

| Condition | Health Result |
|---|---|
| Server is stopped | CRITICAL |
| CPU or memory >= 85% | CRITICAL |
| CPU or memory >= 70% | WARNING |
| Otherwise | HEALTHY |

## Server Inventory

The application monitors four simulated servers:

- web-server-01
- database-server-01
- app-server-01
- backup-server-01

## Key Python Concepts

**Functions:** Reusable blocks of code that perform specific tasks.

**Parameters and arguments:** Allow server information to be passed into functions.

**Return statements:** Send health assessment results back to the main program.

**For loops:** Process multiple servers automatically.

**Lists and dictionaries:** Organize server inventory information.

## How to Run

From the repository root:

```bash
python week-01/day-04/server_functions.py
```

## Key Learning Outcome

This exercise demonstrates how Python functions and loops can work together to automate repetitive infrastructure monitoring tasks.

These concepts provide a foundation for more advanced cloud automation using AWS Boto3.

## Screenshots

Execution screenshots are stored in the `screenshots/` directory.

## Future Improvements

- Add monitoring summary counters.
- Introduce input validation and exception handling.
- Separate functions into Python modules.
- Integrate AWS Boto3 for real EC2 monitoring.
