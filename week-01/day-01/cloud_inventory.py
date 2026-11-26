#Cloud Server Information Script

aws_region = "us-east-1"
server_name = "web-server-01"
server_type = "t2.micro"
environment = "development"
cpu_usage = 35.5
server_running = True
server_count = 5


print("===== SERVER INFORMATION =====")
print("Server Name:", server_name)
print("Instance Type:", server_type)
print("AWS Region:", aws_region)
print("Environment:", environment)
print("CPU Usage:", cpu_usage, "%")
print("Server Running:", server_running)
print("Total Servers:", server_count)
print("==============================")
