# Week 2 Day 5
# Application Deployment Validation

def validate_config(application):

    errors = []
    warnings = []

    # Check application name
    if not application.get("name"):
        errors.append("Application name is missing")

    # Check environment
    if application.get("environment") not in ["staging", "production"]:
        errors.append("Invalid deployment environment")

    # Check debug mode
    if (
        application.get("environment") == "production"
        and application.get("debug") is True
    ):
        errors.append("Debug mode must be disabled in production")

    # Check application port
    port = application.get("port")

    if not isinstance(port, int) or isinstance(port, bool) or not 1 <= port <= 65535:
        errors.append("Invalid application port")

    # Check replicas
    replicas = application.get("replicas")

    if not isinstance(replicas, int) or isinstance(replicas, bool) or replicas < 1:
        errors.append("Invalid replica count")
    elif replicas == 1:
        warnings.append("Only one application replica configured")

    # Check database configuration
    if not application.get("database_url"):
        errors.append("Database configuration is missing")

    return errors, warnings


if __name__ == "__main__":

    from deployment_config import application

    errors, warnings = validate_config(application)

    print("===== DEPLOYMENT READINESS CHECK =====")
    print("Total errors:", len(errors))
    print("Total warnings:", len(warnings))

    for error in errors:
        print("ERROR:", error)

    for warning in warnings:
        print("WARNING:", warning)

    if errors:
        print("DEPLOYMENT STATUS: NOT READY")
    else:
        print("DEPLOYMENT STATUS: READY")