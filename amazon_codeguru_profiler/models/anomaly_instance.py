from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .user_feedback import UserFeedback, UserFeedbackDict


class AnomalyInstance(SdkBaseModel):
    id: str
    """The universally unique identifier (UUID) of an instance of an anomaly in a metric."""

    start_time: RFC3339DateTime = Field(alias="startTime")
    """The start time of the period during which the metric is flagged as anomalous. This is specified using the ISO
    8601 format. For example, 2020-06-01T13:15:02.001Z represents 1 millisecond past June 1, 2020 1:15:02 PM UTC."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endTime")
    """The end time of the period during which the metric is flagged as anomalous. This is specified using the ISO 8601
    format. For example, 2020-06-01T13:15:02.001Z represents 1 millisecond past June 1, 2020 1:15:02 PM UTC."""

    user_feedback: Optional[UserFeedback] = Field(default=UNSET, alias="userFeedback")


class AnomalyInstanceDict(TypedDict):
    id: str
    start_time: RFC3339DateTime
    end_time: NotRequired[RFC3339DateTime]
    user_feedback: NotRequired[UserFeedbackDict]
