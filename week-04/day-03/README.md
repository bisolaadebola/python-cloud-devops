# Week 4 – Day 3: AWS S3 Bucket Inventory and Security Checker

## Project Overview

Built a Python-based AWS S3 inventory tool using Boto3 to list S3 buckets, identify their AWS regions and inspect public access block configurations.

## Technologies
- Python 3
- Boto3
- AWS S3
- AWS IAM

## Features
- Lists S3 buckets in the authenticated AWS account.
- Retrieves bucket regions.
- Checks bucket-level public access block configuration.
- Reports security settings.
- Handles AWS API permission errors.

## How to Run

From the repository root:

```bash
py week-04/day-03/s3_inventory.py
```

## AWS Operations Used
- `list_buckets()`
- `get_bucket_location()`
- `get_public_access_block()`

## DevOps Relevance

Automated S3 inventory and configuration checks help cloud engineers understand storage resources and identify buckets requiring security review.

## Security

This project uses read-only AWS API operations. It does not modify bucket settings or upload, delete or create objects.

## Learning Outcomes

Practised Boto3 S3 clients, AWS API calls, security configuration inspection and exception handling.