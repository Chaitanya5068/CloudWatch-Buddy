from datetime import datetime, timedelta, timezone

from src.config import METRIC_PERIOD


def get_cpu_utilization(client, instance_id):
    end_time = datetime.now(timezone.utc)
    start_time = end_time - timedelta(minutes=20)

    response = client.get_metric_statistics(
        Namespace="AWS/EC2",
        MetricName="CPUUtilization",
        Dimensions=[{"Name": "InstanceId", "Value": instance_id}],
        StartTime=start_time,
        EndTime=end_time,
        Period=METRIC_PERIOD,
        Statistics=["Average"],
    )

    datapoints = response["Datapoints"]
    if not datapoints:
        return None

    latest = max(datapoints, key=lambda item: item["Timestamp"])
    return round(latest["Average"], 2)
