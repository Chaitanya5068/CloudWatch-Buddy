import csv
import os
import subprocess
import sys
from pathlib import Path

from src.demo import DemoCloudWatch, DemoEC2
from src.core.monitor import monitor_instances


def test_demo_health():
    rows = monitor_instances(DemoEC2(), DemoCloudWatch())
    assert [row["health"] for row in rows] == [
        "HEALTHY", "WARNING", "NOT_RUNNING", "CRITICAL", "NO_DATA", "STALE_DATA"
    ]


def test_demo_cli(tmp_path):
    root = Path(__file__).resolve().parents[1]
    env = dict(os.environ, REPORT_DIR=str(tmp_path / "reports"),
               LOG_DIR=str(tmp_path / "logs"), AWS_EC2_METADATA_DISABLED="true")
    for key in ("AWS_ACCESS_KEY_ID", "AWS_SECRET_ACCESS_KEY", "AWS_SESSION_TOKEN", "AWS_PROFILE"):
        env.pop(key, None)
    result = subprocess.run(
        [sys.executable, "-m", "src.main", "--demo"],
        cwd=root, env=env, capture_output=True, text=True, timeout=30,
    )
    assert result.returncode == 0, result.stderr
    reports = list((tmp_path / "reports").glob("*.csv"))
    assert len(reports) == 1
    with reports[0].open(newline="", encoding="utf-8") as stream:
        rows = list(csv.DictReader(stream))
    assert len(rows) == 6
    assert all(row["instance_id"].startswith("i-demo-") for row in rows)
    log = (tmp_path / "logs" / "monitoring.log").read_text(encoding="utf-8")
    assert "DEMO MODE" in log
    assert "STALE_DATA" in log
