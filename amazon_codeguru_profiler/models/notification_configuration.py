from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .channel import Channel, ChannelDict


class NotificationConfiguration(SdkBaseModel):
    channels: Optional[list[Channel]] = UNSET
    """List of up to two channels to be used for sending notifications for events detected from the application
    profile."""


class NotificationConfigurationDict(TypedDict):
    channels: NotRequired[list[ChannelDict]]
