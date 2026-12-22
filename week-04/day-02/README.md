# Week 4 – Day 2: AWS EC2 Infrastructure Inventory

## Project Overview

Built a Python-based AWS EC2 inventory tool using Boto3 to retrieve and display EC2 instance information in the us-east-1 region.

## Technologies
- Python 3
- Boto3
- AWS EC2
- AWS SDK

## Features
- Connects to the EC2 service.
- Retrieves EC2 instance information.
- Displays instance IDs.
- Identifies instance types.
- Reports instance states.
- Calculates the total number of EC2 instances.

## How to Run

```bash
py week-04/day-02/ec2_inventory.py
```

## AWS API Used

`describe_instances()`

This is a read-only EC2 operation used to retrieve instance information.

## DevOps Relevance

Automated EC2 inventory helps DevOps engineers understand their cloud infrastructure, monitor resources and reduce manual AWS Console checks.

## Learning Outcomes

Practised Boto3 service clients, EC2 API calls, Python dictionaries, nested loops and cloud infrastructure reporting.