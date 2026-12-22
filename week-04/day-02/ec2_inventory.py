# Week 4 Day 2
# AWS EC2 Infrastructure Inventory

import boto3

region = "us-east-1"

ec2 = boto3.client("ec2", region_name=region)

print("===== AWS EC2 INVENTORY =====")
print("Region:", region)

try:
    response = ec2.describe_instances()

    instance_count = 0

    for reservation in response["Reservations"]:

        for instance in reservation["Instances"]:

            instance_count += 1

            instance_id = instance["InstanceId"]
            state = instance["State"]["Name"]
            instance_type = instance["InstanceType"]

            print("\nInstance ID:", instance_id)
            print("Instance Type:", instance_type)
            print("Instance State:", state)

    print("\n===== INVENTORY SUMMARY =====")
    print("Total EC2 Instances:", instance_count)

except Exception as error:
    print("EC2 INVENTORY FAILED:", error)

print("\nInventory completed!")