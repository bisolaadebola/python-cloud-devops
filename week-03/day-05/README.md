# Week 3 – Day 5: Python API Health Checker

## Project Overview

Built a Python API Health Checker that sends HTTP requests to a public test API, checks response status codes, retrieves JSON data and handles HTTP and connection errors.

The project uses Python's built-in `urllib` library, avoiding additional package installations.

## Technologies

- Python 3
- urllib
- json
- HTTP requests
- Exception handling

## Features

- Sends HTTP GET requests to an API endpoint.
- Checks HTTP response status codes.
- Identifies healthy and unhealthy endpoints.
- Retrieves and processes JSON responses.
- Handles HTTP errors such as 404.
- Handles connection errors and request timeouts.

## API Used

JSONPlaceholder public testing API:

https://jsonplaceholder.typicode.com/

## How to Run

From the repository root:

```bash
py week-03/day-05/api_health_checker.py
```

## Test Results

The project was tested using an invalid API endpoint.

Expected result:

- HTTP ERROR: 404
- API STATUS: UNHEALTHY
- API health check completed successfully.

## DevOps Relevance

API health checks are useful for monitoring application availability, validating microservices, troubleshooting service failures and checking application endpoints.

## Learning Outcomes

- Understanding HTTP requests and response codes.
- Working with JSON API responses.
- Handling HTTP and connection errors.
- Building basic API monitoring automation.
- Using Python's built-in HTTP libraries without external installations.

## Future Improvements

- Monitor multiple API endpoints.
- Measure API response times.
- Generate health reports.
- Integrate API checks into GitHub Actions.
- Send alerts when services become unavailable.