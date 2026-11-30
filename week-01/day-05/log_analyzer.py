
# Week 1 - Day 5
# Python Application Log Analyzer

log_file = "week-01/day-05/application.log"

error_count = 0
warning_count = 0
critical_count = 0
info_count = 0

print("===== APPLICATION LOG ANALYZER =====")

try:
    # Read the application log file
    with open(log_file, "r") as file:
        logs = file.readlines()

    # Analyze each log entry
    for log in logs:

        if "CRITICAL" in log:
            critical_count += 1
            print("CRITICAL FOUND:", log.strip())

        elif "ERROR" in log:
            error_count += 1
            print("ERROR FOUND:", log.strip())

        elif "WARNING" in log:
            warning_count += 1
            print("WARNING FOUND:", log.strip())

        elif "INFO" in log:
            info_count += 1

    # Display summary
    print("\n===== LOG ANALYSIS SUMMARY =====")
    print("Total Log Entries:", len(logs))
    print("Total Errors:", error_count)
    print("Total Warnings:", warning_count)
    print("Total Critical Messages:", critical_count)
    print("Total Information Messages:", info_count)
    print("================================")

except FileNotFoundError:
    print("ERROR: Log file not found.")
    print("Please check the file path.")
