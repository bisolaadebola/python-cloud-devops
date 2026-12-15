# Week 3 Day 3
# Python Application Log Manager

import logging

# Configure logging
logging.basicConfig(
    filename="week-03/day-03/logs/application.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)

print("===== APPLICATION MONITORING =====")

# Simulate application activities
logger.info("Application started successfully")

logger.info("Database connection established")

logger.warning("High CPU usage detected")

logger.error("Payment service connection failed")

logger.info("Application monitoring completed")

print("Application events recorded successfully!")

print("Log file: week-03/day-03/logs/application.log")

# Read and count log errors

error_count = 0
warning_count = 0

with open("week-03/day-03/logs/application.log", "r") as file:

    for line in file:

        if "ERROR" in line:
            error_count += 1

        elif "WARNING" in line:
            warning_count += 1

print("\n===== LOG ANALYSIS =====")
print("Total errors:", error_count)
print("Total warnings:", warning_count)