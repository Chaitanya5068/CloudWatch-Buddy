def publish_notification(sns_client, topic_arn, subject, message):
    return sns_client.publish(
        TopicArn=topic_arn,
        Subject=subject,
        Message=message,
    )
