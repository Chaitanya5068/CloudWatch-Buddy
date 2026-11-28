from unittest.mock import Mock

from src.core.health_analyzer import analyze_health
from src.services.cloudwatch_service import get_cpu_metric


def test_stale_metric():
    instance = {
        "state": "running",
        "system_status": "ok",
        "instance_status": "ok",
        "cpu_utilization": 20,
        "metric_age_seconds": 901,
    }
    assert analyze_health(instance) == "STALE_DATA"


def test_empty_metric():
    client = Mock()
    client.get_metric_statistics.return_value = {"Datapoints": []}
    assert get_cpu_metric(client, "i-123")["cpu_utilization"] is None
