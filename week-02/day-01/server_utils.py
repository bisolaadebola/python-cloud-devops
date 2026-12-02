# Reusable server monitoring functions

def check_cpu(cpu):
    if cpu >= 85:
        return "CRITICAL"
    elif cpu >= 70:
        return "WARNING"
    else:
        return "HEALTHY"


def check_memory(memory):
    if memory >= 85:
        return "CRITICAL"
    elif memory >= 70:
        return "WARNING"
    else:
        return "HEALTHY"


def check_disk(disk):
    if disk >= 85:
        return "CRITICAL"
    elif disk >= 70:
        return "WARNING"
    else:
        return "HEALTHY"