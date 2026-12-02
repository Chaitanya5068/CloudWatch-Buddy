import os
from dotenv import load_dotenv

load_dotenv()

AWS_REGION = os.getenv("AWS_REGION", "ap-south-1")
PROJECT_TAG = os.getenv("PROJECT_TAG", "CloudWatch-Buddy")
REPORT_DIR = os.getenv("REPORT_DIR", "reports")
LOG_DIR = os.getenv("LOG_DIR", "logs")

def validate_settings(threshold, period, project):
    if not 0 < threshold <= 100:
        raise ValueError("CPU_THRESHOLD must be in (0, 100]")
    if period < 60 or period > 600 or period % 60:
        raise ValueError("METRIC_PERIOD must be a multiple of 60 between 60 and 600")
    if not project.strip():
        raise ValueError("PROJECT_TAG must not be empty")

CPU_THRESHOLD = float(os.getenv("CPU_THRESHOLD", "80"))
METRIC_PERIOD = int(os.getenv("METRIC_PERIOD", "300"))
validate_settings(CPU_THRESHOLD, METRIC_PERIOD, PROJECT_TAG)
