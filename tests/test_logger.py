from unittest.mock import Mock

from src.utils import logger


def test_setup_logger(tmp_path, monkeypatch):
    monkeypatch.setattr(logger, "LOG_DIR", tmp_path / "logs")
    configure = Mock()
    monkeypatch.setattr(logger.logging, "basicConfig", configure)
    logger.setup_logger()
    handlers = configure.call_args.kwargs["handlers"]
    try:
        assert (tmp_path / "logs" / "monitoring.log").exists()
        assert handlers[0].maxBytes == 5 * 1024 * 1024
        assert handlers[0].backupCount == 3
    finally:
        for handler in handlers:
            handler.close()
