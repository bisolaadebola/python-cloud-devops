
# Week 1 - Day 4
# Multi-Server Monitoring Using Functions and Loops


# Function to evaluate server health
def check_server_health(server_name, cpu, memory, status):

    if status != "running":
        return "CRITICAL"

    elif cpu >= 85 or memory >= 85:
        return "CRITICAL"

    elif cpu >= 70 or memory >= 70:
        return "WARNING"

    else:
        return "HEALTHY"


# Server inventory
servers = [
    {
        "name": "web-server-01",
        "cpu": 45,
        "memory": 50,
        "status": "running"
    },
    {
        "name": "database-server-01",
        "cpu": 92,
        "memory": 85,
        "status": "running"
    },
    {
        "name": "app-server-01",
        "cpu": 75,
        "memory": 60,
        "status": "running"
    },
    {
        "name": "backup-server-01",
        "cpu": 20,
        "memory": 30,
        "status": "stopped"
    }
]


# Monitor all servers
print("===== MULTI-SERVER HEALTH REPORT =====")

for server in servers:

    result = check_server_health(
        server["name"],
        server["cpu"],
        server["memory"],
        server["status"]
    )

    print("\nServer:", server["name"])
    print("CPU:", server["cpu"], "%")
    print("Memory:", server["memory"], "%")
    print("Status:", server["status"])
    print("Health:", result)

print("\n===== MONITORING COMPLETE =====")

 

    