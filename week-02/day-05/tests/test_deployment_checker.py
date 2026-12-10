from deployment_checker import validate_config


def test_valid_production_configuration():
    application = {
        "name": "ecommerce-api",
        "environment": "production",
        "debug": False,
        "port": 8080,
        "replicas": 3,
        "database_url": "configured"
    }

    errors, warnings = validate_config(application)

    assert errors == []
    assert warnings == []


def test_debug_mode_enabled_in_production():
    application = {
        "name": "ecommerce-api",
        "environment": "production",
        "debug": True,
        "port": 8080,
        "replicas": 3,
        "database_url": "configured"
    }

    errors, warnings = validate_config(application)

    assert "Debug mode must be disabled in production" in errors


def test_invalid_application_port():
    application = {
        "name": "ecommerce-api",
        "environment": "production",
        "debug": False,
        "port": 70000,
        "replicas": 3,
        "database_url": "configured"
    }

    errors, warnings = validate_config(application)

    assert "Invalid application port" in errors


def test_single_replica_generates_warning():
    application = {
        "name": "ecommerce-api",
        "environment": "production",
        "debug": False,
        "port": 8080,
        "replicas": 1,
        "database_url": "configured"
    }

    errors, warnings = validate_config(application)

    assert errors == []
    assert "Only one application replica configured" in warnings