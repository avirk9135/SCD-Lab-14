from notifications.channel import NotificationChannel
from notifications.notification import Notification


class EmailChannel(NotificationChannel):
    """Simulated email delivery: builds a receipt and sends nothing."""

    name = "email"

    def send(self, notification: Notification) -> str:
        """Return the email receipt.

        Args:
            notification: The message to format.

        Returns:
            "[email] to <recipient>: <subject>". The body is not included.
        """
        return f"[email] to {notification.recipient}: {notification.subject}"
