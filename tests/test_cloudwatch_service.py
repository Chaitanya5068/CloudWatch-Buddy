import boto3
from botocore.stub import Stubber, ANY
from datetime import datetime, timezone

from src.services.cloudwatch_service import get_cpu_utilization


def test_get_cpu_utilization():
    client = boto3.client(
        "cloudwatch",
        region_name="ap-south-1",
        aws_access_key_id="testing",
        aws_secret_access_key="testing",
    )
    stubber = Stubber(client)
    stubber.add_response(
        "get_metric_statistics",
        {
            "Datapoints": [
                {"Timestamp": datetime(2026, 11, 28, 11, 0, tzinfo=timezone.utc), "Average": 42.345},
                {"Timestamp": datetime(2026, 11, 28, 12, 0, tzinfo=timezone.utc), "Average": 55.678},
            ]
        },
        {
            "Namespace": "AWS/EC2",
            "MetricName": "CPUUtilization",
            "Dimensions": [{"Name": "InstanceId", "Value": "i-123"}],
            "StartTime": ANY,
            "EndTime": ANY,
            "Period": 300,
            "Statistics": ["Average"],
        },
    )

    with stubber:
        cpu = get_cpu_utilization(client, "i-123")

    assert cpu == 55.68
