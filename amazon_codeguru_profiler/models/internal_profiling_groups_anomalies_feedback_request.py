from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InternalProfilingGroupsAnomaliesFeedbackRequest(SdkBaseModel):
    type_: str = Field(alias="type")
    """The feedback tpye. Thee are two valid values, Positive and Negative."""

    comment: Optional[str] = UNSET
    """Optional feedback about this anomaly."""


class InternalProfilingGroupsAnomaliesFeedbackRequestDict(TypedDict):
    type_: str
    comment: NotRequired[str]
