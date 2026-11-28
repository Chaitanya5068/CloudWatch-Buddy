import argparse
import logging

from botocore.exceptions import BotoCoreError, ClientError


def main(argv=()):
    parser = argparse.ArgumentParser(description="CloudWatch Buddy EC2 monitoring")
    parser.add_argument("--demo", action="store_true", help="Use offline simulated AWS responses")
    args = parser.parse_args(argv)
    logger = logging.getLogger(__name__)
    try:
        from src.core.monitor import monitor_instances
        from src.utils.logger import setup_logger
        from src.utils.report_generator import generate_report

        setup_logger()
        if args.demo:
            from src.demo import DemoCloudWatch, DemoEC2

            logger.info("DEMO MODE: simulated data only; no AWS calls")
            results = monitor_instances(DemoEC2(), DemoCloudWatch())
        else:
            from src.aws_client import get_client

            results = monitor_instances(get_client("ec2"), get_client("cloudwatch"))
        if not results:
            logger.warning("No matching EC2 instances found")
        logger.info("Report generated: %s", generate_report(results))
        return 1 if any(row["health"] == "ERROR" for row in results) else 0
    except (ClientError, BotoCoreError, OSError, ValueError):
        logger.exception("Monitoring execution failed")
        return 1


if __name__ == "__main__":
    raise SystemExit(main(None))
