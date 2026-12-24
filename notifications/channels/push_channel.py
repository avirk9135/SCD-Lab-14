from notifications.channel import NotificationChannel
from notifications.notification import Notification


class PushChannel(NotificationChannel):
    """Simulated push delivery: builds a receipt and sends nothing."""

    name = "push"

    def send(self, notification: Notification) -> str:
        """Return the push receipt.

        Args:
            notification: The message to format.

        Returns:
            "[push] to device of <recipient>: <subject>". The body is not included.
        """
        return f"[push] to device of {notification.recipient}: {notification.subject}"
