from src.config import CPU_THRESHOLD, METRIC_PERIOD

def analyze_health(instance):
    if instance["state"] != "running":
        return "NOT_RUNNING"
    if instance["system_status"] == "impaired" or instance["instance_status"] == "impaired":
        return "CRITICAL"
    cpu = instance.get("cpu_utilization")
    if cpu is None:
        return "NO_DATA"
    age = instance.get("metric_age_seconds")
    if age is not None and age > 3 * METRIC_PERIOD:
        return "STALE_DATA"
    if instance["system_status"] != "ok" or instance["instance_status"] != "ok":
        return "UNKNOWN"
    return "WARNING" if cpu > CPU_THRESHOLD else "HEALTHY"
