from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Channel(SdkBaseModel):
    id: Optional[str] = UNSET
    """Unique identifier for each Channel in the notification configuration of a Profiling Group. A random UUID for
    channelId is used when adding a channel to the notification configuration if not specified in the request."""

    uri: str
    """Unique arn of the resource to be used for notifications. We support a valid SNS topic arn as a channel uri."""

    event_publishers: list[str] = Field(alias="eventPublishers")
    """List of publishers for different type of events that may be detected in an application from the profile. Anomaly
    detection is the only event publisher in Profiler."""


class ChannelDict(TypedDict):
    id: NotRequired[str]
    uri: str
    event_publishers: list[str]
