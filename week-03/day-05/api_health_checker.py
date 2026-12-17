
# Week 3 Day 5
# Python API Health Checker
# Using Python's built-in urllib library

import json
from urllib.request import urlopen
from urllib.error import HTTPError, URLError
from socket import timeout

api_url = api_url = "https://jsonplaceholder.typicode.com/invalid-endpoint"

print("===== API HEALTH CHECKER =====")
print("Checking:", api_url)

try:
    with urlopen(api_url, timeout=10) as response:

        status_code = response.status
        print("HTTP Status Code:", status_code)

        if status_code == 200:
            print("API STATUS: HEALTHY")

            data = json.loads(response.read().decode("utf-8"))

            print("\n===== API RESPONSE =====")
            print("Post ID:", data["id"])
            print("User ID:", data["userId"])
            print("Title:", data["title"])

        else:
            print("API STATUS: UNHEALTHY")

except HTTPError as error:
    print("HTTP ERROR:", error.code)
    print("API STATUS: UNHEALTHY")

except URLError as error:
    print("CONNECTION ERROR:", error.reason)

except timeout:
    print("API ERROR: Request timed out")

print("\nAPI health check completed!")
