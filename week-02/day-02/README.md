# Week 2 – Day 2: Python Infrastructure Inventory and Reporting Tool

## Project Overview

This project demonstrates how Python can read structured infrastructure data from a JSON file, display server information, and generate a CSV inventory report.

The goal is to understand how cloud and DevOps engineers can use Python to automate infrastructure reporting and organize server inventory data.

## Technologies Used

- Python 3
- JSON
- CSV
- Visual Studio Code
- Git and GitHub

## Project Structure

```text
day-02/
├── servers.json
├── inventory_report.py
├── server_inventory.csv
├── README.md
└── screenshots/
```

## What the Script Does

1. Imports Python's built-in `json` and `csv` modules.
2. Reads server information from `servers.json`.
3. Loads the JSON data using `json.load()`.
4. Loops through the server records and displays their details.
5. Creates a CSV file using `csv.DictWriter()`.
6. Writes the column headers and server records into `server_inventory.csv`.

## Infrastructure Inventory

The project uses five simulated servers:

| Server | Instance ID | CPU | Status | Region |
|---|---|---:|---|---|
| web-server-01 | i-001 | 45% | Running | us-east-1 |
| database-server-01 | i-002 | 92% | Running | us-east-1 |
| app-server-01 | i-003 | 75% | Running | us-west-2 |
| backup-server-01 | i-004 | 20% | Stopped | us-east-1 |
| monitoring-server-01 | i-005 | 35% | Running | us-east-1 |

## How to Run

From the repository root, run:

```bash
python week-02/day-02/inventory_report.py
```

The script displays the server inventory in the terminal and generates:

```text
week-02/day-02/server_inventory.csv
```

## Key Python Concepts Learned

- Importing built-in Python modules
- Reading JSON files with `json.load()`
- Accessing dictionary values
- Iterating through lists of dictionaries
- Writing CSV files with `csv.DictWriter()`
- Generating reports automatically from structured data

## DevOps Relevance

Infrastructure teams need reliable ways to collect, organize, and report information about cloud resources.

This exercise introduces a foundation for automating infrastructure inventory reporting. The same concepts can later be applied to AWS resource data collected through Boto3.

## Project Outcome

Successfully built a Python script that reads five server records from JSON, displays the inventory, and automatically generates a CSV report.

**Next step:** Apply these skills to real cloud infrastructure data using AWS Boto3.