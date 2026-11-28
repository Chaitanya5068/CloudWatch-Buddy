import csv
from datetime import datetime, timezone
from pathlib import Path

from src.config import REPORT_DIR


def generate_report(instances):
    directory = Path(REPORT_DIR)
    directory.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S_%f")
    filename = directory / f"ec2_report_{timestamp}.csv"

    fields = [
        "instance_id",
        "name",
        "instance_type",
        "state",
        "private_ip",
        "cpu_utilization",
        "system_status",
        "instance_status",
        "health",
    ]

    with filename.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(instances)

    return filename
