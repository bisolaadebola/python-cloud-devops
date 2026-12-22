import boto3

region = "us-east-1"

try:
    sts = boto3.client("sts", region_name=region)
    identity = sts.get_caller_identity()

    print("===== AWS CONNECTION REPORT =====")
    print("Connection: SUCCESS")
    print("Account ID:", identity["Account"])
    print("ARN:", identity["Arn"])
    print("Region:", region)
    print("=================================")

except Exception as error:
    print("AWS CONNECTION FAILED:", error)