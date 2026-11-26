# Week 1 – Day 2: Python Server Health Checker

## Project Overview

The Server Health Checker is a Python automation exercise designed to evaluate basic server health using CPU, memory and disk utilization, together with server running status.

The script collects infrastructure information from the user and evaluates the inputs using Python conditional statements.

## Learning Objectives

- Understand Python user input using `input()`.
- Convert input into numeric values using `float()`.
- Apply comparison operators.
- Implement conditional statements using `if`, `elif` and `else`.
- Use logical operators such as `or`.
- Understand string methods such as `.strip()` and `.lower()`.
- Apply Python logic to a practical infrastructure monitoring scenario.

## Infrastructure Metrics

| Metric | Critical Threshold | Warning Threshold |
|---|---:|---:|
| CPU | 85% | 70% |
| Memory | 85% | 70% |
| Disk | 90% | 75% |

These thresholds are exercise-specific examples.

## Health Evaluation Logic

The script evaluates:

1. Whether the server is running.
2. Whether CPU, memory or disk utilization has reached critical thresholds.
3. Whether resource utilization has reached warning thresholds.
4. Otherwise, the server is reported as healthy.

## Technologies

- Python 3
- Visual Studio Code
- Git
- GitHub

## Execution

Run the script from the repository root:

```bash
python week-01/day-02/server_health_checker.py
```

## Test Scenarios

| Scenario | Input | Expected Result |
|---|---|---|
| Healthy server | CPU 40%, Memory 50%, Disk 60% | HEALTHY |
| High CPU | CPU 90% | CRITICAL |
| High memory | Memory 90% | CRITICAL |
| Stopped server | Status: no | CRITICAL |
| High disk | Disk 95% | CRITICAL |
| Elevated disk | Disk 80% | WARNING |

## Key Learning Outcome

This exercise demonstrates how Python can evaluate infrastructure conditions and produce automated health assessments.

It establishes the foundation for more advanced monitoring and cloud automation using Python and AWS Boto3.

## Screenshots

See the `screenshots/` directory for code and execution evidence.

## Next Steps

- Introduce Python loops.
- Monitor multiple servers.
- Improve input validation.
- Explore automated system monitoring.
