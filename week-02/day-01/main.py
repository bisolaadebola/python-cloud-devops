# Import functions from another Python file

from server_utils import check_cpu, check_memory, check_disk

# Server metrics
server_name = "web-server-01"
cpu = 92
memory = 60
disk = 90

# Run monitoring checks
cpu_status = check_cpu(cpu)
memory_status = check_memory(memory)
disk_status = check_disk(disk)

# Display results
print("SERVER MONITORING REPORT")
print("------------------------")

print("Server:", server_name)
print("CPU Status:", cpu_status)
print("Memory Status:", memory_status)
print("Disk Status:", disk_status)
