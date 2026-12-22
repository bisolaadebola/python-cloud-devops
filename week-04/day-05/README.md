# Week 4 – Day 5: AWS Cloud Infrastructure Inventory Capstone

## Project Overview
Developed a Python-based AWS infrastructure inventory tool using Boto3. The tool collects information across EC2, S3 and IAM and generates a consolidated JSON inventory report.

## Technologies
- Python 3
- Boto3
- AWS EC2
- AWS S3
- AWS IAM
- JSON

## Features
- Retrieves EC2 instance IDs, types and states.
- Lists S3 buckets and their AWS regions.
- Counts IAM users, roles and customer-managed policies.
- Handles AWS API errors independently.
- Generates a JSON infrastructure inventory report.

## How to Run
```bash
py week-04/day-05/aws_cloud_inventory.py
```

## AWS Operations
- EC2: `describe_instances()`
- S3: `list_buckets()`, `get_bucket_location()`
- IAM: `list_users()`, `list_roles()`, `list_policies()`

## DevOps Relevance
Cloud infrastructure inventory automation helps engineers understand deployed resources, support infrastructure audits and improve operational visibility.

## Security
The project uses read-only AWS API operations. It does not create, modify or delete AWS resources.

The generated inventory report may contain internal infrastructure identifiers and should be reviewed before being shared publicly.
