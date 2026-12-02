import logging
from botocore.exceptions import BotoCoreError, ClientError
from src.core.health_analyzer import analyze_health
from src.services.cloudwatch_service import get_cpu_metric
from src.services.ec2_service import get_instance_health, get_instances

logger = logging.getLogger(__name__)

def monitor_instances(ec2, cloudwatch):
    results = []
    for instance in get_instances(ec2):
        instance.update(cpu_utilization=None, metric_timestamp=None,
                        metric_age_seconds=None, system_status="unknown",
                        instance_status="unknown", health="UNKNOWN")
        try:
            if instance["state"] == "running":
                instance.update(get_instance_health(ec2, instance["instance_id"]))
                instance.update(get_cpu_metric(cloudwatch, instance["instance_id"]))
            instance["health"] = analyze_health(instance)
            logger.info("Instance=%s Health=%s", instance["instance_id"], instance["health"])
        except (ClientError, BotoCoreError):
            instance["health"] = "ERROR"
            logger.exception("Monitoring failed for %s", instance["instance_id"])
        results.append(instance)
    return results
