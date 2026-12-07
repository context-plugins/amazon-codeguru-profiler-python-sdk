from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Pattern(SdkBaseModel):
    id: Optional[str] = UNSET
    """The universally unique identifier (UUID) of this pattern."""

    name: Optional[str] = UNSET
    """The name for this pattern."""

    description: Optional[str] = UNSET
    """The description of the recommendation. This explains a potential inefficiency in a profiled application."""

    resolution_steps: Optional[str] = Field(default=UNSET, alias="resolutionSteps")
    """A string that contains the steps recommended to address the potential inefficiency."""

    target_frames: Optional[list[list[str]]] = Field(default=UNSET, alias="targetFrames")
    """A list of frame names that were searched during the analysis that generated a recommendation."""

    threshold_percent: Optional[float] = Field(default=UNSET, alias="thresholdPercent")
    """The percentage of time an application spends in one method that triggers a recommendation. The percentage of time
    is the same as the percentage of the total gathered sample counts during analysis."""

    counters_to_aggregate: Optional[list[str]] = Field(default=UNSET, alias="countersToAggregate")
    """A list of the different counters used to determine if there is a match."""


class PatternDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    resolution_steps: NotRequired[str]
    target_frames: NotRequired[list[list[str]]]
    threshold_percent: NotRequired[float]
    counters_to_aggregate: NotRequired[list[str]]
