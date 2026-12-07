from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .notification_configuration import NotificationConfiguration, NotificationConfigurationDict


class GetNotificationConfigurationResponse(SdkBaseModel):
    notification_configuration: NotificationConfiguration = Field(alias="notificationConfiguration")


class GetNotificationConfigurationResponseDict(TypedDict):
    notification_configuration: NotificationConfigurationDict
