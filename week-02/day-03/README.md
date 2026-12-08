# Week 2 – Day 3: YAML Configuration Reader

## Project Overview
Built a Python script that reads application configuration from a YAML file using the PyYAML library.

## Technologies
- Python 3
- YAML
- PyYAML
- VS Code

## What I Built
- Created an application configuration file.
- Stored application, container and resource settings in YAML.
- Used `yaml.safe_load()` to read the configuration.
- Accessed nested configuration values using Python dictionaries.
- Tested configuration changes without modifying the Python script.

## Key Concepts
- YAML indentation and key-value pairs
- Installing Python packages with pip
- Reading YAML using `yaml.safe_load()`
- Accessing nested dictionaries
- Separating configuration from application code

## Run the Project

Install the dependency:

```bash
python -m pip install pyyaml
```

Run:

```bash
python week-02/day-03/config_reader.py
```

## DevOps Relevance
YAML is widely used in Kubernetes manifests, CI/CD workflows and application configuration. Reading YAML programmatically is a useful foundation for Python-based DevOps automation.

## Outcome
Successfully created a Python YAML reader that displays application configuration and responds to changes in the YAML file.