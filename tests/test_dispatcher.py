import unittest

from notifications.channel import NotificationChannel
from notifications.channels.email_channel import EmailChannel
from notifications.channels.push_channel import PushChannel
from notifications.channels.sms_channel import SMSChannel
from notifications.dispatcher import NotificationDispatcher
from notifications.notification import Notification

NOTE = Notification("fa23-bse-064", "Tech Talk moved", "Now in Hall B at 3 PM.")


class BrokenChannel(NotificationChannel):
    name = "broken"

    def send(self, notification):
        raise RuntimeError("provider down")


class DispatcherTests(unittest.TestCase):
    def test_every_configured_channel_fires(self):
        receipts = NotificationDispatcher([EmailChannel(), SMSChannel(), PushChannel()]).dispatch(NOTE)
        self.assertEqual(len(receipts), 3)
        self.assertTrue(receipts[0].startswith("[email]"))
        self.assertTrue(receipts[1].startswith("[sms]"))
        self.assertTrue(receipts[2].startswith("[push]"))

    def test_sms_is_truncated_to_160_chars(self):
        long_note = Notification("x", "S", "y" * 500)
        text = SMSChannel().send(long_note).split(": ", 1)[1]
        self.assertLessEqual(len(text), 160)

    def test_one_failing_channel_does_not_stop_others(self):
        receipts = NotificationDispatcher([BrokenChannel(), EmailChannel()]).dispatch(NOTE)
        self.assertIn("FAILED", receipts[0])
        self.assertTrue(receipts[1].startswith("[email]"))

    def test_no_channels_is_valid(self):
        self.assertEqual(NotificationDispatcher([]).dispatch(NOTE), [])


if __name__ == "__main__":
    unittest.main()
