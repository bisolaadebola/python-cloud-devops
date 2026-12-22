
import boto3
import json
from datetime import datetime, timezone
from botocore.exceptions import ClientError, BotoCoreError

REGION = "us-east-1"

ec2 = boto3.client("ec2", region_name=REGION)
s3 = boto3.client("s3", region_name=REGION)
iam = boto3.client("iam")

report = {
    "generated_at": datetime.now(timezone.utc).isoformat(),
    "region": REGION,
    "ec2": {},
    "s3": {},
    "iam": {},
    "errors": []
}

print("=" * 45)
print("       AWS CLOUD INFRASTRUCTURE INVENTORY")
print("=" * 45)


# 1. EC2 INVENTORY
try:
    instances = []

    paginator = ec2.get_paginator("describe_instances")

    for page in paginator.paginate():
        for reservation in page["Reservations"]:
            for instance in reservation["Instances"]:
                instances.append({
                    "instance_id": instance["InstanceId"],
                    "instance_type": instance["InstanceType"],
                    "state": instance["State"]["Name"]
                })

    report["ec2"] = {
        "total_instances": len(instances),
        "instances": instances
    }

    print("\nEC2 INVENTORY")
    print("Total instances:", len(instances))

    for instance in instances:
        print(
            instance["instance_id"],
            "|",
            instance["instance_type"],
            "|",
            instance["state"]
        )

except (ClientError, BotoCoreError) as error:
    report["errors"].append({
        "service": "EC2",
        "message": str(error)
    })
    print("\nEC2 inventory failed:", error)


# 2. S3 INVENTORY
try:
    buckets = s3.list_buckets()["Buckets"]
    bucket_inventory = []

    for bucket in buckets:
        location = s3.get_bucket_location(
            Bucket=bucket["Name"]
        )

        bucket_region = (
            location["LocationConstraint"] or "us-east-1"
        )

        bucket_inventory.append({
            "bucket_name": bucket["Name"],
            "region": bucket_region
        })

    report["s3"] = {
        "total_buckets": len(bucket_inventory),
        "buckets": bucket_inventory
    }

    print("\nS3 INVENTORY")
    print("Total buckets:", len(bucket_inventory))

    for bucket in bucket_inventory:
        print(
            bucket["bucket_name"],
            "|",
            bucket["region"]
        )

except (ClientError, BotoCoreError) as error:
    report["errors"].append({
        "service": "S3",
        "message": str(error)
    })
    print("\nS3 inventory failed:", error)


# 3. IAM INVENTORY
try:
    def count_iam_resources(operation, result_key, **kwargs):
        total = 0
        paginator = iam.get_paginator(operation)

        for page in paginator.paginate(**kwargs):
            total += len(page[result_key])

        return total

    total_users = count_iam_resources(
        "list_users", "Users"
    )

    total_roles = count_iam_resources(
        "list_roles", "Roles"
    )

    total_policies = count_iam_resources(
        "list_policies", "Policies", Scope="Local"
    )

    report["iam"] = {
        "total_users": total_users,
        "total_roles": total_roles,
        "total_customer_managed_policies": total_policies
    }

    print("\nIAM INVENTORY")
    print("Total users:", total_users)
    print("Total roles:", total_roles)
    print("Customer-managed policies:", total_policies)

except (ClientError, BotoCoreError) as error:
    report["errors"].append({
        "service": "IAM",
        "message": str(error)
    })
    print("\nIAM inventory failed:", error)


# 4. SAVE JSON REPORT
report_file = "week4_aws_inventory_report.json"

try:
    with open(report_file, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    print("\n" + "=" * 45)
    print("AWS INVENTORY SUMMARY")
    print("=" * 45)
    print("EC2 instances:", report["ec2"].get("total_instances", "Unavailable"))
    print("S3 buckets:", report["s3"].get("total_buckets", "Unavailable"))
    print("IAM users:", report["iam"].get("total_users", "Unavailable"))
    print("IAM roles:", report["iam"].get("total_roles", "Unavailable"))
    print("Errors:", len(report["errors"]))
    print("JSON report saved:", report_file)

except OSError as error:
    print("Could not save JSON report:", error)

print("\nAWS inventory completed!")
