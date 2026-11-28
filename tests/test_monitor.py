from unittest.mock import Mock
from botocore.exceptions import ClientError
from src.core import monitor

def test_partial_failure(monkeypatch):
    monkeypatch.setattr(monitor, "get_instances", lambda _: [
        {"instance_id": "i-1", "state": "running"},
        {"instance_id": "i-2", "state": "stopped"}])
    monkeypatch.setattr(monitor, "get_instance_health", Mock(side_effect=ClientError(
        {"Error": {"Code": "AccessDenied", "Message": "denied"}}, "DescribeInstanceStatus")))
    rows = monitor.monitor_instances(Mock(), Mock())
    assert [row["health"] for row in rows] == ["ERROR", "NOT_RUNNING"]
