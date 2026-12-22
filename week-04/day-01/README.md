# Week 4 – Day 1: Connecting Python to AWS with Boto3

## Project Overview

Established a connection between Python and AWS using Boto3, the AWS SDK for Python.

The project retrieves AWS account identity information using the Security Token Service (STS).

## Technologies
- Python 3
- Boto3
- AWS CLI
- AWS STS
- AWS IAM authentication

## Features
- Connects Python to AWS.
- Retrieves AWS account identity.
- Displays the AWS account ID and ARN.
- Uses the configured AWS region.
- Handles connection errors.

## How to Run

```bash
py week-04/day-01/aws_connection.py
```

## DevOps Relevance

Boto3 enables infrastructure automation and programmatic interaction with AWS services. Secure authentication is essential when developing cloud automation tools.

## Security

AWS credentials are obtained through the existing AWS CLI credential configuration rather than hardcoded in the Python script.

## Learning Outcomes

Practised AWS authentication, Boto3 clients, STS and secure cloud connectivity.