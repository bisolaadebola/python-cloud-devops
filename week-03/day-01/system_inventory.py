# Week 3 Day 1
# Python System and Directory Inventory Tool

import os
from pathlib import Path

# Define the project directory
project_dir = Path("week-03/day-01")

print("===== SYSTEM INVENTORY REPORT =====")

# Check whether the directory exists
if project_dir.exists():
    print("Directory status: FOUND")

    # Count files and directories
    files = 0
    folders = 0
    total_size = 0

    for item in project_dir.iterdir():

        if item.is_file():
            files += 1
            total_size += item.stat().st_size
            print("FILE:", item.name)

        elif item.is_dir():
            folders += 1
            print("FOLDER:", item.name)

    print("\n===== SUMMARY =====")
    print("Total files:", files)
    print("Total folders:", folders)
    print("Total file size:", total_size, "bytes")

else:
    print("Directory not found!")

# Display current working directory
print("\nCurrent working directory:", os.getcwd())

print("\nInventory completed successfully!")