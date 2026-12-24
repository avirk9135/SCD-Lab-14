# API reference

| Name | Parameters | Returns | Notes |
|---|---|---|---|
| `Notification` | `recipient: str, subject: str, body: str` | `Notification` | Immutable message. Fields are not validated. |
| `NotificationChannel` | none | abstract | Interface for channels. Cannot be instantiated. |
| `NotificationChannel.send` | `notification: Notification` | `str` | Abstract. Returns a receipt and may raise any exception. |
| `NotificationDispatcher` | `channels: Iterable[NotificationChannel]` | `NotificationDispatcher` | Copies the channels and keeps their order. |
| `NotificationDispatcher.dispatch` | `notification: Notification` | `List[str]` | One receipt per channel. A failure becomes a `FAILED` receipt and is not raised. |
| `discover_channels` | none | `List[NotificationChannel]` | One instance of each channel, sorted by name. Import errors and `TypeError` are not caught. |
| `EmailChannel.send` | `notification: Notification` | `str` | Receipt has the subject only. |
| `PushChannel.send` | `notification: Notification` | `str` | Receipt has the subject only. |
| `SMSChannel.send` | `notification: Notification` | `str` | Text is cut at `MAX_LEN` (160) characters without a warning. |
| `WhatsAppChannel.send` | `notification: Notification` | `str` | Subject in bold, followed by the body. |

The four channel classes take no constructor parameters.
