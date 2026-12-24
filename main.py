from notifications.dispatcher import NotificationDispatcher
from notifications.notification import Notification
from notifications.registry import discover_channels


if __name__ == "__main__":
    dispatcher = NotificationDispatcher(discover_channels())
    note = Notification("fa23-bse-064", "Tech Talk moved", "Now in Hall B at 3 PM.")
    for receipt in dispatcher.dispatch(note):
        print(receipt)
