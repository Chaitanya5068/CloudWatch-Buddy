import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path

from src.config import LOG_DIR


def setup_logger():
    Path(LOG_DIR).mkdir(parents=True, exist_ok=True)

    file_handler = RotatingFileHandler(
        Path(LOG_DIR) / "monitoring.log",
        maxBytes=5 * 1024 * 1024,
        backupCount=3,
        encoding="utf-8",
    )

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
        handlers=[file_handler, logging.StreamHandler()],
    )
