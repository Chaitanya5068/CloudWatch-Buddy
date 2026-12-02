from unittest.mock import Mock

from src import aws_client


def test_get_client(monkeypatch):
    session = Mock()
    monkeypatch.setattr(aws_client, "session", session)
    assert aws_client.get_client("ec2") is session.client.return_value
    session.client.assert_called_once_with("ec2", config=aws_client.client_config)
