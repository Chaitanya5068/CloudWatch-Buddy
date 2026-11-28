from src.core.health_analyzer import analyze_health


def test_healthy_instance():
    instance = {
        "state": "running",
        "system_status": "ok",
        "instance_status": "ok",
        "cpu_utilization": 30,
    }
    assert analyze_health(instance) == "HEALTHY"


def test_high_cpu():
    instance = {
        "state": "running",
        "system_status": "ok",
        "instance_status": "ok",
        "cpu_utilization": 95,
    }
    assert analyze_health(instance) == "WARNING"


def test_stopped_instance():
    instance = {"state": "stopped"}
    assert analyze_health(instance) == "NOT_RUNNING"


def test_failed_health_check():
    instance = {
        "state": "running",
        "system_status": "impaired",
        "instance_status": "ok",
        "cpu_utilization": 20,
    }
    assert analyze_health(instance) == "CRITICAL"


def test_missing_cpu():
    instance = {
        "state": "running",
        "system_status": "ok",
        "instance_status": "ok",
        "cpu_utilization": None,
    }
    assert analyze_health(instance) == "NO_DATA"
