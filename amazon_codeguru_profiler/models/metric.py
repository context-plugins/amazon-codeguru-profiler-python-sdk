from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Metric(SdkBaseModel):
    frame_name: str = Field(alias="frameName")
    """The name of the method that appears as a frame in any stack in a profile."""

    type_: str = Field(alias="type")
    """A type that specifies how a metric for a frame is analyzed. The supported value AggregatedRelativeTotalTime is an
    aggregation of the metric value for one frame that is calculated across the occurences of all frames in a
    profile."""

    thread_states: list[str] = Field(alias="threadStates")
    """The list of application runtime thread states that is used to calculate the metric value for the frame."""


class MetricDict(TypedDict):
    frame_name: str
    type_: str
    thread_states: list[str]
