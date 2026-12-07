from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .frame_metric_datum import FrameMetricDatum, FrameMetricDatumDict
from .timestamp_structure import TimestampStructure, TimestampStructureDict


class BatchGetFrameMetricDataResponse(SdkBaseModel):
    start_time: RFC3339DateTime = Field(alias="startTime")
    """The start time of the time period for the returned time series values. This is specified using the ISO 8601
    format. For example, 2020-06-01T13:15:02.001Z represents 1 millisecond past June 1, 2020 1:15:02 PM UTC."""

    end_time: RFC3339DateTime = Field(alias="endTime")
    """The end time of the time period for the returned time series values. This is specified using the ISO 8601 format.
    For example, 2020-06-01T13:15:02.001Z represents 1 millisecond past June 1, 2020 1:15:02 PM UTC."""

    resolution: str
    """Resolution or granularity of the profile data used to generate the time series. This is the value used to jump
    through time steps in a time series. There are 3 valid values. P1D — 1 day PT1H — 1 hour PT5M — 5 minutes"""

    end_times: list[TimestampStructure] = Field(alias="endTimes")
    """List of instances, or time steps, in the time series. For example, if the period is one day (PT24H)), and the
    resolution is five minutes (PT5M), then there are 288 endTimes in the list that are each five minutes appart."""

    unprocessed_end_times: dict[str, Any] = Field(alias="unprocessedEndTimes")
    """List of instances which remained unprocessed. This will create a missing time step in the list of end times."""

    frame_metric_data: list[FrameMetricDatum] = Field(alias="frameMetricData")
    """Details of the metrics to request a time series of values. The metric includes the name of the frame, the
    aggregation type to calculate the metric value for the frame, and the thread states to use to get the count for the
    metric value of the frame."""


class BatchGetFrameMetricDataResponseDict(TypedDict):
    start_time: RFC3339DateTime
    end_time: RFC3339DateTime
    resolution: str
    end_times: list[TimestampStructureDict]
    unprocessed_end_times: dict[str, Any]
    frame_metric_data: list[FrameMetricDatumDict]
