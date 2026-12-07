from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .frame_metric import FrameMetric, FrameMetricDict


class ProfilingGroupsFramesMetricsRequest(SdkBaseModel):
    frame_metrics: Optional[list[FrameMetric]] = Field(default=UNSET, alias="frameMetrics")
    """The details of the metrics that are used to request a time series of values. The metric includes the name of the
    frame, the aggregation type to calculate the metric value for the frame, and the thread states to use to get the
    count for the metric value of the frame."""


class ProfilingGroupsFramesMetricsRequestDict(TypedDict):
    frame_metrics: NotRequired[list[FrameMetricDict]]
