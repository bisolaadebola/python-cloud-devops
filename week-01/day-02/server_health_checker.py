
# Week 1 - Day 2
# Python Server Health Checker

print("=================================")
print("       SERVER HEALTH CHECKER")
print("=================================")

# Collect server information

server_name = input("Enter server name: ")

cpu_usage = float(input("Enter CPU usage (%): "))

memory_usage = float(input("Enter memory usage (%): "))

disk_usage = float(input("Enter disk usage (%): "))

server_status = input(
    "Is the server running? (yes/no): "
).strip().lower()

# Display server information

print("\n========== HEALTH REPORT ==========")

print("Server Name:", server_name)
print("CPU Usage:", cpu_usage, "%")
print("Memory Usage:", memory_usage, "%")
print("Disk Usage:", disk_usage, "%")
print("Server Status:", server_status)

# Evaluate server health

if server_status != "yes":
    print("STATUS: CRITICAL - Server is not running.")

elif cpu_usage >= 85 or memory_usage >= 85 or disk_usage >= 90:
    print("STATUS: CRITICAL - High resource utilization.")

elif cpu_usage >= 70 or memory_usage >= 70 or disk_usage >= 75:
    print("STATUS: WARNING - Resource utilization is elevated.")

else:
    print("STATUS: HEALTHY - Server is operating normally.")


print("=================================")