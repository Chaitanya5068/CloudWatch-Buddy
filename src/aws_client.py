import boto3
from botocore.config import Config

from src.config import AWS_REGION


session = boto3.Session(region_name=AWS_REGION)
client_config = Config(retries={"max_attempts": 3, "mode": "standard"})


def get_client(service_name):
    return session.client(service_name, config=client_config)
