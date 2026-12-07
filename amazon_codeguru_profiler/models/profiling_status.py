from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .aggregated_profile_time import AggregatedProfileTime, AggregatedProfileTimeDict


class ProfilingStatus(SdkBaseModel):
    latest_agent_profile_reported_at: Optional[RFC3339DateTime] = Field(
        default=UNSET, alias="latestAgentProfileReportedAt"
    )
    """The date and time when the most recent profile was received. Specify using the ISO 8601 format. For example,
    2020-06-01T13:15:02.001Z represents 1 millisecond past June 1, 2020 1:15:02 PM UTC."""

    latest_aggregated_profile: Optional[AggregatedProfileTime] = Field(default=UNSET, alias="latestAggregatedProfile")
    latest_agent_orchestrated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="latestAgentOrchestratedAt")
    """The date and time when the profiling agent most recently pinged back. Specify using the ISO 8601 format. For
    example, 2020-06-01T13:15:02.001Z represents 1 millisecond past June 1, 2020 1:15:02 PM UTC."""


class ProfilingStatusDict(TypedDict):
    latest_agent_profile_reported_at: NotRequired[RFC3339DateTime]
    latest_aggregated_profile: NotRequired[AggregatedProfileTimeDict]
    latest_agent_orchestrated_at: NotRequired[RFC3339DateTime]
