# Week 3 Day 2
# Python System Diagnostics Tool

import subprocess

commands = [
    ["whoami"],
    ["hostname"],
    ["date"],
    ["pwd"],
    ["ls"] ,
    ["this-command-does-not-exist"]
]

print("===== SYSTEM DIAGNOSTICS REPORT =====")

for command in commands:

    print("\nExecuting:", " ".join(command))

    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True
        )

        if result.returncode == 0:
            print("STATUS: SUCCESS")
            print("OUTPUT:", result.stdout.strip())

        else:
            print("STATUS: FAILED")
            print("ERROR:", result.stderr.strip())

    except FileNotFoundError:
        print("STATUS: FAILED")
        print("ERROR: Command not found:", command[0])

print("\nSystem diagnostics completed!")