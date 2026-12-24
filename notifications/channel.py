from abc import ABC, abstractmethod

from notifications.notification import Notification


class NotificationChannel(ABC):
    """Strategy interface: every delivery channel implements send().

    Attributes:
        name: Label used to order channels and to mark failed receipts.
            Each subclass should override it.
    """

    name: str = "channel"

    @abstractmethod
    def send(self, notification: Notification) -> str:
        """Deliver the notification.

        Args:
            notification: The message to deliver.

        Returns:
            A one-line receipt, by convention starting with "[<name>]".

        Raises:
            Exception: An implementation may raise any exception if delivery
                fails. The dispatcher records it but does not retry, so any
                retry or clean-up is the channel's own responsibility.
        """
