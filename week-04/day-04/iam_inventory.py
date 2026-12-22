
import boto3
from botocore.exceptions import ClientError

iam = boto3.client("iam")

print("===== AWS IAM INVENTORY =====")

try:
    # Retrieve IAM users
    users = list(iam.get_paginator("list_users").paginate())
    user_list = [
        user
        for page in users
        for user in page["Users"]
    ]

    # Retrieve IAM roles
    roles = list(iam.get_paginator("list_roles").paginate())
    role_list = [
        role
        for page in roles
        for role in page["Roles"]
    ]

    # Retrieve customer-managed policies
    policies = list(
        iam.get_paginator("list_policies").paginate(
            Scope="Local"
        )
    )
    policy_list = [
        policy
        for page in policies
        for policy in page["Policies"]
    ]

    print("\n===== IAM USERS =====")
    for user in user_list:
        print("Username:", user["UserName"])

    print("\n===== IAM ROLES =====")
    for role in role_list:
        print("Role:", role["RoleName"])

    print("\n===== CUSTOMER-MANAGED POLICIES =====")
    for policy in policy_list:
        print("Policy:", policy["PolicyName"])

    print("\n===== INVENTORY SUMMARY =====")
    print("Total IAM Users:", len(user_list))
    print("Total IAM Roles:", len(role_list))
    print("Total Customer-Managed Policies:", len(policy_list))

except ClientError as error:
    print("IAM INVENTORY FAILED:", error)

print("\nIAM inventory completed!")
