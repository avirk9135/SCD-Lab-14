# Campus Notification Dispatcher

## Overview

Sends one campus notification through several channels: email, push, SMS and WhatsApp. Each channel is a separate class (Strategy pattern), and new ones are found automatically. If one channel fails, the others still run.

The channels are simulated. They return a text receipt and do not contact any real service.

| Path | Purpose |
|---|---|
| `main.py` | Demo that sends one notification through every channel |
| `notifications/` | The dispatcher, the channel interface and channel discovery |
| `notifications/channels/` | One file per channel |
| `tests/` | Unit tests |
| `API.md` | API reference |

## Installation

You need Python 3 (tested on 3.11, 3.12 and 3.14). Open a terminal in the folder that contains `main.py`, then run:

```
python -m pip install -r requirements.txt
```

The project uses only the standard library, so this installs nothing.

## Usage

Run the demo:

```
python main.py
```

Expected output:

```
[email] to fa23-bse-064: Tech Talk moved
[push] to device of fa23-bse-064: Tech Talk moved
[sms] to fa23-bse-064: Tech Talk moved: Now in Hall B at 3 PM.
[whatsapp] to fa23-bse-064: *Tech Talk moved* - Now in Hall B at 3 PM.
```

Run the tests:

```
python -m unittest -v
```

`tests/test_open_closed.py` fails if an existing source file is edited. After an intended edit, run `python tests/make_baseline.py` to record the new version.

## Examples

Run these from the folder that contains `main.py`.

### Choose the channels yourself

```python
from notifications.channels.email_channel import EmailChannel
from notifications.channels.sms_channel import SMSChannel
from notifications.dispatcher import NotificationDispatcher
from notifications.notification import Notification

dispatcher = NotificationDispatcher([SMSChannel(), EmailChannel()])
for receipt in dispatcher.dispatch(Notification("fa23-bse-064", "Quiz", "Room 12")):
    print(receipt)
```

```
[sms] to fa23-bse-064: Quiz: Room 12
[email] to fa23-bse-064: Quiz
```

### Handle a failing channel

`dispatch()` does not raise when a channel fails, so check the receipts.

```python
from notifications.channel import NotificationChannel
from notifications.channels.email_channel import EmailChannel
from notifications.dispatcher import NotificationDispatcher
from notifications.notification import Notification


class BrokenChannel(NotificationChannel):
    name = "broken"

    def send(self, notification):
        raise RuntimeError("provider down")


dispatcher = NotificationDispatcher([BrokenChannel(), EmailChannel()])
for receipt in dispatcher.dispatch(Notification("fa23-bse-064", "Quiz", "Room 12")):
    print(receipt)
```

```
[broken] FAILED: provider down
[email] to fa23-bse-064: Quiz
```

### Add a channel

Create a file in `notifications/channels/` with a class that extends `NotificationChannel` directly, sets `name` and implements `send()`. `main.py` picks it up on the next run.
