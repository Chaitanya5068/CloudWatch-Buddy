import os

# Set deterministic configuration before test modules import src.config.
os.environ.update(AWS_REGION="ap-south-1", PROJECT_TAG="CloudWatch-Buddy",
                  CPU_THRESHOLD="80", METRIC_PERIOD="300")
