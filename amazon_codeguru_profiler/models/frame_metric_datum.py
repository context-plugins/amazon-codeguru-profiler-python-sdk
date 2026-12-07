from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .frame_metric import FrameMetric, FrameMetricDict


class FrameMetricDatum(SdkBaseModel):
    frame_metric: FrameMetric = Field(alias="frameMetric")
    values: list[float]
    """A list of values that are associated with a frame metric."""


class FrameMetricDatumDict(TypedDict):
    frame_metric: FrameMetricDict
    values: list[float]
