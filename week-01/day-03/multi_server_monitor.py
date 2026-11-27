
# Week 1 - Day 3
# Multi-Server Monitoring Automation

print("======================================")
print("       MULTI-SERVER MONITOR")
print("======================================")

# Server inventory
# These are simulated server metrics for practice.

servers = [
    {
        "name": "web-server-01",
        "cpu": 45,
        "memory": 50,
        "disk": 60,
        "status": "running"
    },
    {
        "name": "database-server-01",
        "cpu": 92,
        "memory": 85,
        "disk": 95,
        "status": "running"
    },
    {
        "name": "app-server-01",
        "cpu": 75,
        "memory": 60,
        "disk": 80,
        "status": "running"
    },
    {
        "name": "backup-server-01",
        "cpu": 20,
        "memory": 30,
        "disk": 40,
        "status": "stopped"
    }
]

# Initialize monitoring counters

healthy_count = 0
warning_count = 0
critical_count = 0

# Monitor each server

for server in servers:

    print("\nServer:", server["name"])
    print("CPU Usage:", server["cpu"], "%")
    print("Memory Usage:", server["memory"], "%")
    print("Disk Usage:", server["disk"], "%")
    if server["status"] != "running":

        print("STATUS: CRITICAL - Server is stopped.")
        critical_count += 1

    elif server["cpu"] >= 85 or server["memory"] >= 85 or server["disk"] >= 90:

        print("STATUS: CRITICAL - High resource utilization.")
        critical_count += 1

    elif server["cpu"] >= 70 or server["memory"] >= 70 or server["disk"] >= 75:

        print("STATUS: WARNING - Resource utilization is elevated.")
        warning_count += 1

    else:

        print("STATUS: HEALTHY - Server is operating normally.")
        healthy_count += 1

    print("--------------------------------------")

# Display monitoring summary

print("\n========== MONITORING SUMMARY ==========")

print("Total Servers:", len(servers))
print("Healthy Servers:", healthy_count)
print("Warning Servers:", warning_count)
print("Critical Servers:", critical_count)

print("========================================")

attempt = 1
connection_successful = False

while attempt <= 5:

    print("Checking connection...")

    # Simulate a successful connection on attempt 3
    if attempt == 3:
        connection_successful = True
        print("Connection successful!")
        break

    print("Connection failed. Retrying...")
    attempt += 1

if not connection_successful:
    print("Maximum attempts reached.")

