# Week 2 - Day 3
# YAML Configuration Reader

import yaml

config_file = "week-02/day-03/app_config.yaml"

with open(config_file, "r") as file:
    config = yaml.safe_load(file)

print("===== APPLICATION CONFIGURATION =====")

print("Application:", config["application"]["name"])
print("Environment:", config["application"]["environment"])
print("Replicas:", config["application"]["replicas"])

print("\n===== CONTAINER CONFIGURATION =====")

print("Image:", config["container"]["image"])
print("Port:", config["container"]["port"])

print("\n===== RESOURCE CONFIGURATION =====")

print("CPU:", config["resources"]["cpu"])
print("Memory:", config["resources"]["memory"])

print("\nConfiguration loaded successfully!")