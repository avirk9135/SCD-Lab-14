from notifications.channel import NotificationChannel
from notifications.notification import Notification


class WhatsAppChannel(NotificationChannel):
    """Simulated WhatsApp delivery: builds a receipt and sends nothing."""

    name = "whatsapp"

    def send(self, notification: Notification) -> str:
        """Return the WhatsApp receipt, with the subject in bold (*subject*).

        Args:
            notification: The message to format.

        Returns:
            "[whatsapp] to <recipient>: *<subject>* - <body>".
        """
        return f"[whatsapp] to {notification.recipient}: *{notification.subject}* - {notification.body}"
