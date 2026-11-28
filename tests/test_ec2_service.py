import boto3
from botocore.stub import Stubber

from src.services.ec2_service import get_instance_health, get_instances


def ec2_client():
    return boto3.client(
        "ec2",
        region_name="ap-south-1",
        aws_access_key_id="testing",
        aws_secret_access_key="testing",
    )


def test_get_instances():
    client = ec2_client()
    stubber = Stubber(client)
    stubber.add_response(
        "describe_instances",
        {
            "Reservations": [
                {
                    "Instances": [
                        {
                            "InstanceId": "i-123",
                            "InstanceType": "t3.micro",
                            "State": {"Name": "running"},
                            "PrivateIpAddress": "10.0.0.10",
                            "Tags": [
                                {"Key": "Project", "Value": "CloudWatch-Buddy"},
                                {"Key": "Name", "Value": "buddy-ec2-1"},
                            ],
                        }
                    ]
                }
            ]
        },
        {
            "Filters": [
                {"Name": "tag:Project", "Values": ["CloudWatch-Buddy"]},
                {
                    "Name": "instance-state-name",
                    "Values": ["running", "stopped", "pending", "stopping"],
                },
            ]
        },
    )

    with stubber:
        instances = get_instances(client)

    assert instances[0]["name"] == "buddy-ec2-1"
    assert instances[0]["instance_id"] == "i-123"


def test_get_instance_health():
    client = ec2_client()
    stubber = Stubber(client)
    stubber.add_response(
        "describe_instance_status",
        {
            "InstanceStatuses": [
                {
                    "InstanceStatus": {"Status": "ok"},
                    "SystemStatus": {"Status": "ok"},
                }
            ]
        },
        {"InstanceIds": ["i-123"], "IncludeAllInstances": True},
    )

    with stubber:
        health = get_instance_health(client, "i-123")

    assert health == {"system_status": "ok", "instance_status": "ok"}
