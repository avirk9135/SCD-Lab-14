from typing import Iterable, List

from notifications.channel import NotificationChannel
from notifications.notification import Notification


class NotificationDispatcher:
    """Sends one notification through every channel it was constructed with.

    The dispatcher knows nothing about email, SMS or push: it only depends on
    the NotificationChannel interface. New channels are added at construction
    time, so this class never has to change.
    """

    def __init__(self, channels: Iterable[NotificationChannel]):
        """Store the channels to use.

        Args:
            channels: Channels in the order they should be tried. The iterable
                is copied, so changing it later has no effect. It may be empty.
        """
        self._channels: List[NotificationChannel] = list(channels)

    def dispatch(self, notification: Notification) -> List[str]:
        """Send the notification through every channel, in order.

        A channel that raises an Exception does not stop the others and the
        error is not re-raised. Callers must check the receipts for "FAILED".

        Args:
            notification: The message to send.

        Returns:
            One receipt per channel, in channel order. A failed channel gives
            "[<name>] FAILED: <error>". The list is empty if there are no
            channels.
        """
        receipts = []
        for channel in self._channels:
            try:
                receipts.append(channel.send(notification))
            except Exception as exc:  # one failing channel must not block the rest
                receipts.append(f"[{channel.name}] FAILED: {exc}")
        return receipts
