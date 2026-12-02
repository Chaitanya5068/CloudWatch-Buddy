import csv
from datetime import datetime, timezone
from pathlib import Path
from src.config import REPORT_DIR

FIELDS = ["instance_id", "name", "instance_type", "state", "private_ip",
          "cpu_utilization", "metric_timestamp", "metric_age_seconds",
          "system_status", "instance_status", "health"]

def safe_cell(value):
    if isinstance(value, str) and value.lstrip().startswith(("=", "+", "-", "@")):
        return "'" + value
    return value

def generate_report(instances):
    directory = Path(REPORT_DIR)
    directory.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S_%f")
    filename = directory / f"ec2_report_{timestamp}.csv"
    with filename.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        for row in instances:
            writer.writerow({key: safe_cell(row.get(key)) for key in FIELDS})
    return filename
