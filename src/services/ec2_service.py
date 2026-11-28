from src.config import PROJECT_TAG


def get_instances(ec2_client):
    instances = []
    paginator = ec2_client.get_paginator("describe_instances")
    pages = paginator.paginate(
        Filters=[
            {"Name": "tag:Project", "Values": [PROJECT_TAG]},
            {
                "Name": "instance-state-name",
                "Values": ["running", "stopped", "pending", "stopping"],
            },
        ]
    )

    for page in pages:
        for reservation in page["Reservations"]:
            for instance in reservation["Instances"]:
                tags = {tag["Key"]: tag["Value"] for tag in instance.get("Tags", [])}
                instances.append(
                    {
                        "instance_id": instance["InstanceId"],
                        "name": tags.get("Name", "Unnamed"),
                        "instance_type": instance["InstanceType"],
                        "state": instance["State"]["Name"],
                        "private_ip": instance.get("PrivateIpAddress", "N/A"),
                    }
                )

    return instances


def get_instance_health(ec2_client, instance_id):
    response = ec2_client.describe_instance_status(
        InstanceIds=[instance_id],
        IncludeAllInstances=True,
    )
    statuses = response["InstanceStatuses"]

    if not statuses:
        return {"system_status": "unknown", "instance_status": "unknown"}

    status = statuses[0]
    return {
        "system_status": status.get("SystemStatus", {}).get("Status", "unknown"),
        "instance_status": status.get("InstanceStatus", {}).get("Status", "unknown"),
    }
