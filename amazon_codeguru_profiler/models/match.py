from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Match(SdkBaseModel):
    target_frames_index: Optional[int] = Field(default=UNSET, alias="targetFramesIndex")
    """The target frame that triggered a match."""

    frame_address: Optional[str] = Field(default=UNSET, alias="frameAddress")
    """The location in the profiling graph that contains a recommendation found during analysis."""

    threshold_breach_value: Optional[float] = Field(default=UNSET, alias="thresholdBreachValue")
    """The value in the profile data that exceeded the recommendation threshold."""


class MatchDict(TypedDict):
    target_frames_index: NotRequired[int]
    frame_address: NotRequired[str]
    threshold_breach_value: NotRequired[float]
