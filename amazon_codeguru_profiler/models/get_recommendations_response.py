from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .anomaly import Anomaly, AnomalyDict
from .recommendation import Recommendation, RecommendationDict


class GetRecommendationsResponse(SdkBaseModel):
    profiling_group_name: str = Field(alias="profilingGroupName")
    """The name of the profiling group the analysis data is about."""

    profile_start_time: RFC3339DateTime = Field(alias="profileStartTime")
    """The start time of the profile the analysis data is about. This is specified using the ISO 8601 format. For
    example, 2020-06-01T13:15:02.001Z represents 1 millisecond past June 1, 2020 1:15:02 PM UTC."""

    profile_end_time: RFC3339DateTime = Field(alias="profileEndTime")
    """The end time of the profile the analysis data is about. This is specified using the ISO 8601 format. For example,
    2020-06-01T13:15:02.001Z represents 1 millisecond past June 1, 2020 1:15:02 PM UTC."""

    recommendations: list[Recommendation]
    """The list of recommendations that the analysis found for this profile."""

    anomalies: list[Anomaly]
    """The list of anomalies that the analysis has found for this profile."""


class GetRecommendationsResponseDict(TypedDict):
    profiling_group_name: str
    profile_start_time: RFC3339DateTime
    profile_end_time: RFC3339DateTime
    recommendations: list[RecommendationDict]
    anomalies: list[AnomalyDict]
