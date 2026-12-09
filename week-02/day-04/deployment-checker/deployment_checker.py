# Week 2 Day 4
# Application Deployment Readiness Checker

from deployment_config import application

errors = []
warnings = []

print("===== DEPLOYMENT READINESS CHECK =====")

# Check application name
if application["name"]:
    print("Application name: PASS")
else:
    errors.append("Application name is missing")

# Check environment
if application["environment"] in ["staging", "production"]:
    print("Environment: PASS")
else:
    errors.append("Invalid deployment environment")

# Check debug mode
if application["environment"] == "production" and application["debug"]:
    errors.append("Debug mode must be disabled in production")
else:
    print("Debug mode: PASS")

# Check application port
if 1 <= application["port"] <= 65535:
    print("Application port: PASS")
else:
    errors.append("Invalid application port")

# Check replicas
if application["replicas"] >= 2:
    print("Replicas: PASS")
else:
    warnings.append("Only one application replica configured")

# Check database configuration
if application["database_url"]:
    print("Database configuration: PASS")
else:
    errors.append("Database configuration is missing")

# Deployment summary
print("\n===== DEPLOYMENT SUMMARY =====")

print("Total errors:", len(errors))
print("Total warnings:", len(warnings))

for error in errors:
    print("ERROR:", error)

for warning in warnings:
    print("WARNING:", warning)

if errors:
    print("\nDEPLOYMENT STATUS: NOT READY")
else:
    print("\nDEPLOYMENT STATUS: READY")

print("==============================")