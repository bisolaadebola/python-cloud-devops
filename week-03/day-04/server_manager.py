# Week 3 Day 4
# Python Command-Line Server Manager

import argparse

# Create argument parser
parser = argparse.ArgumentParser(
    description="DevOps Server Health Monitoring Tool"
)

# Define command-line arguments
parser.add_argument(
    "--server",
    required=True,
    help="Name of the server"
)

parser.add_argument(
    "--cpu",
    type=float,
    required=True,
    help="CPU usage percentage"
)

parser.add_argument(
    "--memory",
    type=float,
    required=True,
    help="Memory usage percentage"
)

# Read command-line arguments
args = parser.parse_args()

server_name = args.server
cpu = args.cpu
memory = args.memory

# Validate input ranges
if not (0 <= cpu <= 100 and 0 <= memory <= 100):
    parser.error("CPU and memory must be between 0 and 100")

# Evaluate server health
if cpu >= 85 or memory >= 85:
    status = "CRITICAL"

elif cpu >= 70 or memory >= 70:
    status = "WARNING"

else:
    status = "HEALTHY"

# Display report
print("\n===== SERVER HEALTH REPORT =====")
print("Server:", server_name)
print("CPU Usage:", cpu, "%")
print("Memory Usage:", memory, "%")
print("Health Status:", status)
print("================================")