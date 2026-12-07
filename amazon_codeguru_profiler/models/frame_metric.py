from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class FrameMetric(SdkBaseModel):
    frame_name: str = Field(alias="frameName")
    """Name of the method common across the multiple occurrences of a frame in an application profile."""

    type_: str = Field(alias="type")
    """A type of aggregation that specifies how a metric for a frame is analyzed. The supported value
    AggregatedRelativeTotalTime is an aggregation of the metric value for one frame that is calculated across the
    occurrences of all frames in a profile."""

    thread_states: list[str] = Field(alias="threadStates")
    """List of application runtime thread states used to get the counts for a frame a derive a metric value."""


class FrameMetricDict(TypedDict):
    frame_name: str
    type_: str
    thread_states: list[str]
