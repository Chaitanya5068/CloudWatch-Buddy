from datetime import datetime, timedelta, timezone
from src.config import METRIC_PERIOD

def get_cpu_metric(client, instance_id):
    now = datetime.now(timezone.utc)
    response = client.get_metric_statistics(
        Namespace="AWS/EC2", MetricName="CPUUtilization",
        Dimensions=[{"Name": "InstanceId", "Value": instance_id}],
        StartTime=now - timedelta(minutes=20), EndTime=now,
        Period=METRIC_PERIOD, Statistics=["Average"],
    )
    points = response["Datapoints"]
    if not points:
        return {"cpu_utilization": None, "metric_timestamp": None, "metric_age_seconds": None}
    latest = max(points, key=lambda item: item["Timestamp"])
    return {"cpu_utilization": round(latest["Average"], 2),
            "metric_timestamp": latest["Timestamp"].isoformat(),
            "metric_age_seconds": max(0, int((now - latest["Timestamp"]).total_seconds()))}

def get_cpu_utilization(client, instance_id):
    return get_cpu_metric(client, instance_id)["cpu_utilization"]
