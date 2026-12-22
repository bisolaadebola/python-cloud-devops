# Week 4 Day 3
# AWS S3 Bucket Inventory and Security Checker

import boto3
from botocore.exceptions import ClientError

s3 = boto3.client("s3")

print("===== AWS S3 INVENTORY =====")

try:
    response = s3.list_buckets()

    buckets = response["Buckets"]

    print("Total S3 Buckets:", len(buckets))

    for bucket in buckets:

        bucket_name = bucket["Name"]

        print("\nBucket:", bucket_name)

        # Check bucket region
        location = s3.get_bucket_location(
            Bucket=bucket_name
        )

        region = location["LocationConstraint"] or "us-east-1"

        print("Region:", region)

        # Check public access block configuration
        try:
            public_access = s3.get_public_access_block(
                Bucket=bucket_name
            )

            settings = public_access["PublicAccessBlockConfiguration"]

            if all(settings.values()):
                print("Public Access Protection: ENABLED")
            else:
                print("Public Access Protection: REVIEW REQUIRED")

        except ClientError as error:

            code = error.response["Error"]["Code"]

            if code in [
                "NoSuchPublicAccessBlockConfiguration",
                "NoSuchConfiguration"
            ]:
                print("Public Access Protection: NOT CONFIGURED")
            else:
                print("Public Access Check Error:", code)

except ClientError as error:
    print("S3 INVENTORY FAILED:", error)

print("\nS3 inventory completed!")