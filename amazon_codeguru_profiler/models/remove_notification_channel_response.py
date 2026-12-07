from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .notification_configuration import NotificationConfiguration, NotificationConfigurationDict


class RemoveNotificationChannelResponse(SdkBaseModel):
    notification_configuration: Optional[NotificationConfiguration] = Field(
        default=UNSET, alias="notificationConfiguration"
    )


class RemoveNotificationChannelResponseDict(TypedDict):
    notification_configuration: NotRequired[NotificationConfigurationDict]
