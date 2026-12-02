"""Local AWS-shaped responses; no SDK clients or network calls."""
from datetime import timedelta

from src.config import CPU_THRESHOLD, METRIC_PERIOD, PROJECT_TAG

SCENARIOS = (
    ("running", "ok", 24),
    ("running", "ok", 92),
    ("stopped", "ok", None),
    ("running", "impaired", 45),
    ("running", "ok", None),
    ("running", "ok", 35),
)


class DemoEC2:
    def get_paginator(self, operation):
        if operation != "describe_instances":
            raise ValueError(operation)
        return self

    def paginate(self, **kwargs):
        instances = []
        for index, (state, _, _) in enumerate(SCENARIOS, 1):
            instances.append({
                "InstanceId": f"i-demo-{index}",
                "InstanceType": "t3.micro",
                "State": {"Name": state},
                "PrivateIpAddress": f"192.0.2.{index}",
                "Tags": [
                    {"Key": "Name", "Value": f"demo-buddy-ec2-{index}"},
                    {"Key": "Project", "Value": PROJECT_TAG},
                ],
            })
        return [{"Reservations": [{"Instances": instances}]}]

    def describe_instance_status(self, *, InstanceIds, IncludeAllInstances):
        index = int(InstanceIds[0].split("-")[-1])
        _, status, _ = SCENARIOS[index - 1]
        return {"InstanceStatuses": [{
            "SystemStatus": {"Status": status},
            "InstanceStatus": {"Status": "ok"},
        }]}


class DemoCloudWatch:
    def get_metric_statistics(self, **kwargs):
        index = int(kwargs["Dimensions"][0]["Value"].split("-")[-1])
        _, _, cpu = SCENARIOS[index - 1]
        if cpu is None:
            return {"Datapoints": []}
        if index == 1:
            cpu = min(cpu, CPU_THRESHOLD)
        elif index == 2:
            cpu = max(cpu, (CPU_THRESHOLD + 100) / 2)
        age = 3 * METRIC_PERIOD + 1 if index == 6 else 30
        return {"Datapoints": [{
            "Timestamp": kwargs["EndTime"] - timedelta(seconds=age),
            "Average": cpu,
        }]}
