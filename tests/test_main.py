from unittest.mock import Mock

import pytest

from src import aws_client, main
from src.core import monitor
from src.utils import logger, report_generator


@pytest.mark.parametrize("rows, expected", [([], 0), ([{"health": "HEALTHY"}], 0), ([{"health": "ERROR"}], 1)])
def test_main(monkeypatch, rows, expected):
    client = Mock()
    get_client = Mock(return_value=client)
    run = Mock(return_value=rows)
    report = Mock(return_value="report.csv")
    setup = Mock()
    monkeypatch.setattr(aws_client, "get_client", get_client)
    monkeypatch.setattr(monitor, "monitor_instances", run)
    monkeypatch.setattr(report_generator, "generate_report", report)
    monkeypatch.setattr(logger, "setup_logger", setup)
    assert main.main() == expected
    setup.assert_called_once()
    run.assert_called_once_with(client, client)
    report.assert_called_once_with(rows)


def test_main_failure(monkeypatch):
    monkeypatch.setattr(logger, "setup_logger", Mock(side_effect=OSError("disk error")))
    assert main.main() == 1
