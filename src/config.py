import os

from dotenv import load_dotenv


load_dotenv()

AWS_REGION = os.getenv("AWS_REGION", "ap-south-1")
PROJECT_TAG = os.getenv("PROJECT_TAG", "CloudWatch-Buddy")
CPU_THRESHOLD = float(os.getenv("CPU_THRESHOLD", "80"))
METRIC_PERIOD = int(os.getenv("METRIC_PERIOD", "300"))
REPORT_DIR = os.getenv("REPORT_DIR", "reports")
LOG_DIR = os.getenv("LOG_DIR", "logs")
