from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .channel import Channel, ChannelDict


class ProfilingGroupsNotificationConfigurationRequest(SdkBaseModel):
    channels: list[Channel]
    """One or 2 channels to report to when anomalies are detected."""


class ProfilingGroupsNotificationConfigurationRequestDict(TypedDict):
    channels: list[ChannelDict]
