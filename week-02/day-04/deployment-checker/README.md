# Application Deployment Readiness Checker

## Project Overview

A Python-based deployment validation tool that checks application configuration before deployment.

The tool simulates pre-deployment checks commonly used in DevOps and CI/CD workflows to identify configuration errors and warnings before an application is released.

## Technologies

- Python 3
- Python modules and imports
- Dictionaries and lists
- Conditional statements
- Git and GitHub

## Deployment Checks

The tool validates:

- Application name
- Deployment environment
- Production debug mode
- Application port
- Application replica count
- Database configuration

## How It Works

1. Loads application settings from a separate Python configuration module.
2. Checks each configuration setting against defined deployment rules.
3. Records configuration errors and warnings.
4. Displays a deployment readiness report.
5. Determines whether the application is ready for deployment.

## How to Run

From the repository root:

```bash
python week-02/day-04/deployment-checker/deployment_checker.py
```

## Example Results

**Successful validation:**

- Total errors: 0
- Total warnings: 0
- Deployment status: READY

**Production configuration failure:**

When debug mode is enabled in production, the checker reports an error and marks the deployment as NOT READY.

## DevOps Relevance

Deployment validation helps identify configuration problems before they reach production.

This project demonstrates foundational skills that can be extended into automated CI/CD pipeline checks using GitHub Actions.

## Learning Outcomes

- Python configuration management
- Reusable Python modules
- Application deployment validation
- Error and warning handling
- Basic release-readiness automation

## Future Improvements

- Validate environment variables.
- Check application health endpoints.
- Integrate with GitHub Actions.
- Add automated unit tests.
- Validate database connectivity.

**Note:** This is a learning simulation. The database configuration is represented by a placeholder, not a live database connection.