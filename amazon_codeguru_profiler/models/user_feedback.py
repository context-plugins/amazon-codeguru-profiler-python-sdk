from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UserFeedback(SdkBaseModel):
    type_: str = Field(alias="type")
    """Optional Positive or Negative feedback submitted by the user about whether the recommendation is useful or
    not."""


class UserFeedbackDict(TypedDict):
    type_: str
