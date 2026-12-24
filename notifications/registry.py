import importlib
import pkgutil
from typing import List

import notifications.channels as channels_pkg
from notifications.channel import NotificationChannel


def discover_channels() -> List[NotificationChannel]:
    """Composition root: import every module in notifications/channels and
    instantiate each concrete NotificationChannel it defines.

    Dropping a new file into the channels folder is enough to register it,
    so no existing file has to be edited to add a channel.
    Only direct subclasses of NotificationChannel are found.

    Returns:
        One new instance of each channel, sorted by its name attribute.

    Raises:
        TypeError: If a channel does not implement send(), or its constructor
            needs arguments.
        Exception: Any error raised while importing a channel module, such as
            ImportError or SyntaxError. One broken file stops discovery.
    """
    for module in pkgutil.iter_modules(channels_pkg.__path__):
        importlib.import_module(f"{channels_pkg.__name__}.{module.name}")
    found = sorted(NotificationChannel.__subclasses__(), key=lambda c: c.name)
    return [cls() for cls in found if cls.__module__.startswith(channels_pkg.__name__)]
