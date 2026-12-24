from dataclasses import dataclass


@dataclass(frozen=True)
class Notification:
    """A message about a campus event, independent of how it is delivered.

    Instances are immutable, so one channel cannot alter what the next one sends.
    No field is validated: an empty recipient is accepted.

    Attributes:
        recipient: Who receives the message, such as a registration number.
        subject: Short title. Every built-in channel includes it.
        body: Full text. The email and push receipts do not include it.
    """
    recipient: str
    subject: str
    body: str
