import logging
from botocore.exceptions import BotoCoreError, ClientError

def main():
    logger = logging.getLogger(__name__)
    try:
        from src.aws_client import get_client
        from src.core.monitor import monitor_instances
        from src.utils.logger import setup_logger
        from src.utils.report_generator import generate_report
        setup_logger()
        results = monitor_instances(get_client("ec2"), get_client("cloudwatch"))
        if not results:
            logger.warning("No matching EC2 instances found")
        logger.info("Report generated: %s", generate_report(results))
        return 1 if any(row["health"] == "ERROR" for row in results) else 0
    except (ClientError, BotoCoreError, OSError, ValueError):
        logger.exception("Monitoring execution failed")
        return 1

if __name__ == "__main__":
    raise SystemExit(main())
