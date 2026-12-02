from unittest.mock import Mock

from src.services.sns_service import publish_notification


def test_publish_notification():
    client = Mock()
    assert publish_notification(client, "arn:test", "subject", "message") is client.publish.return_value
    client.publish.assert_called_once_with(TopicArn="arn:test", Subject="subject", Message="message")
