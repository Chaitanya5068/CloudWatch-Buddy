from src.config import CPU_THRESHOLD


def analyze_health(instance):
    if instance["state"] != "running":
        return "NOT_RUNNING"

    if instance["system_status"] == "impaired" or instance["instance_status"] == "impaired":
        return "CRITICAL"

    cpu = instance.get("cpu_utilization")
    if cpu is None:
        return "NO_DATA"

    if instance["system_status"] != "ok" or instance["instance_status"] != "ok":
        return "UNKNOWN"

    if cpu > CPU_THRESHOLD:
        return "WARNING"

    return "HEALTHY"
