import logging

from botocore.exceptions import BotoCoreError, ClientError

from src.core.health_analyzer import analyze_health
from src.services.cloudwatch_service import get_cpu_utilization
from src.services.ec2_service import get_instance_health, get_instances


logger = logging.getLogger(__name__)


def monitor_instances(ec2, cloudwatch):
    instances = get_instances(ec2)
    results = []

    for instance in instances:
        instance_id = instance["instance_id"]
        instance.update(
            {
                "cpu_utilization": None,
                "system_status": "unknown",
                "instance_status": "unknown",
                "health": "UNKNOWN",
            }
        )

        try:
            if instance["state"] == "running":
                instance.update(get_instance_health(ec2, instance_id))
                instance["cpu_utilization"] = get_cpu_utilization(cloudwatch, instance_id)

            instance["health"] = analyze_health(instance)
            logger.info(
                "Instance=%s Health=%s CPU=%s",
                instance_id,
                instance["health"],
                instance["cpu_utilization"],
            )
        except (ClientError, BotoCoreError):
            instance["health"] = "ERROR"
            logger.exception("Monitoring failed for %s", instance_id)

        results.append(instance)

    return results
