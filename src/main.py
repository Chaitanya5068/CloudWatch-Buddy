import logging

from botocore.exceptions import BotoCoreError, ClientError

from src.aws_client import get_client
from src.core.monitor import monitor_instances
from src.utils.logger import setup_logger
from src.utils.report_generator import generate_report


def main():
    setup_logger()
    logger = logging.getLogger(__name__)
    logger.info("Monitoring started")

    try:
        ec2 = get_client("ec2")
        cloudwatch = get_client("cloudwatch")
        results = monitor_instances(ec2, cloudwatch)

        if not results:
            logger.warning("No matching EC2 instances found")

        report = generate_report(results)
        logger.info("Report generated: %s", report)
        logger.info("Total instances: %d", len(results))
        logger.info("Monitoring completed")
        return 0
    except (ClientError, BotoCoreError, OSError):
        logger.exception("Monitoring execution failed")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
