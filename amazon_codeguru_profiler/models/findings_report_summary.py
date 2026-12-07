from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class FindingsReportSummary(SdkBaseModel):
    id: Optional[str] = UNSET
    """The universally unique identifier (UUID) of the recommendation report."""

    profiling_group_name: Optional[str] = Field(default=UNSET, alias="profilingGroupName")
    """The name of the profiling group that is associated with the analysis data."""

    profile_start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="profileStartTime")
    """The start time of the profile the analysis data is about. This is specified using the ISO 8601 format. For
    example, 2020-06-01T13:15:02.001Z represents 1 millisecond past June 1, 2020 1:15:02 PM UTC."""

    profile_end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="profileEndTime")
    """The end time of the period during which the metric is flagged as anomalous. This is specified using the ISO 8601
    format. For example, 2020-06-01T13:15:02.001Z represents 1 millisecond past June 1, 2020 1:15:02 PM UTC."""

    total_number_of_findings: Optional[int] = Field(default=UNSET, alias="totalNumberOfFindings")
    """The total number of different recommendations that were found by the analysis."""


class FindingsReportSummaryDict(TypedDict):
    id: NotRequired[str]
    profiling_group_name: NotRequired[str]
    profile_start_time: NotRequired[RFC3339DateTime]
    profile_end_time: NotRequired[RFC3339DateTime]
    total_number_of_findings: NotRequired[int]
