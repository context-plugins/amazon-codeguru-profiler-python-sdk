from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class AggregatedProfileTime(SdkBaseModel):
    start: Optional[RFC3339DateTime] = UNSET
    """The time that aggregation of posted agent profiles for a profiling group starts. The aggregation profile contains
    profiles posted by the agent starting at this time for an aggregation period specified by the period property of the
    AggregatedProfileTime object. Specify start using the ISO 8601 format. For example, 2020-06-01T13:15:02.001Z
    represents 1 millisecond past June 1, 2020 1:15:02 PM UTC."""

    period: Optional[str] = UNSET
    """The aggregation period. This indicates the period during which an aggregation profile collects posted agent
    profiles for a profiling group. Use one of three valid durations that are specified using the ISO 8601 format. P1D —
    1 day PT1H — 1 hour PT5M — 5 minutes"""


class AggregatedProfileTimeDict(TypedDict):
    start: NotRequired[RFC3339DateTime]
    period: NotRequired[str]
