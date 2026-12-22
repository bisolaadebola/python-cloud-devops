# Week 4 – Day 4: AWS IAM Inventory Automation

## Project Overview
Built a Python-based AWS IAM inventory tool using Boto3 to retrieve and report IAM users, roles, and customer-managed policies.

## Technologies
- Python 3
- Boto3
- AWS IAM
- AWS CLI

## Features
- Lists IAM users.
- Lists IAM roles.
- Lists customer-managed IAM policies.
- Generates an inventory summary.
- Handles AWS API errors.

## AWS Operations
- `list_users()`
- `list_roles()`
- `list_policies()`

## How to Run
```bash
py week-04/day-04/iam_inventory.py
```

## DevOps Relevance
IAM inventory automation helps cloud engineers review identity resources, understand access-management structures, and support cloud security audits.

## Security
This project uses read-only IAM API operations. It does not create, modify, or delete IAM resources.
