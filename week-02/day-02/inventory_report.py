
# Week 2 - Day 2
# Python Infrastructure Inventory Tool

import json

# Open the JSON inventory
with open("week-02/day-02/servers.json", "r") as file:
    servers = json.load(file)

# Display server information
print("===== SERVER INVENTORY =====")

for server in servers:
    print("Server:", server["server_name"])
    print("Instance ID:", server["instance_id"])
    print("CPU:", server["cpu"], "%")
    print("Status:", server["status"])
    print("Region:", server["region"])
    print("----------------------------")



import csv

# Generate CSV inventory report

csv_file = "week-02/day-02/server_inventory.csv"

with open(csv_file, "w", newline="") as file:

    fieldnames = [
        "server_name",
        "instance_id",
        "cpu",
        "status",
        "region"
    ]

    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()

    writer.writerows(servers)

print("\nCSV inventory report generated successfully!")
