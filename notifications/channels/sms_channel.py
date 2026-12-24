from notifications.channel import NotificationChannel
from notifications.notification import Notification


class SMSChannel(NotificationChannel):
    """Simulated SMS delivery: builds a receipt and sends nothing.

    Attributes:
        MAX_LEN: Longest text, in characters, before it is cut.
    """

    name = "sms"
    MAX_LEN = 160

    def send(self, notification: Notification) -> str:
        """Return the SMS receipt.

        The text is "<subject>: <body>". Anything past MAX_LEN characters is
        dropped without a warning.

        Args:
            notification: The message to format.

        Returns:
            "[sms] to <recipient>: <text>".
        """
        text = f"{notification.subject}: {notification.body}"[: self.MAX_LEN]
        return f"[sms] to {notification.recipient}: {text}"
