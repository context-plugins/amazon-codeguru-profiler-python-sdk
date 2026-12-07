from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .match import Match, MatchDict
from .pattern import Pattern, PatternDict


class Recommendation(SdkBaseModel):
    all_matches_count: int = Field(alias="allMatchesCount")
    """How many different places in the profile graph triggered a match."""

    all_matches_sum: float = Field(alias="allMatchesSum")
    """How much of the total sample count is potentially affected."""

    pattern: Pattern
    top_matches: list[Match] = Field(alias="topMatches")
    """List of the matches with most impact."""

    start_time: RFC3339DateTime = Field(alias="startTime")
    """The start time of the profile that was used by this analysis. This is specified using the ISO 8601 format. For
    example, 2020-06-01T13:15:02.001Z represents 1 millisecond past June 1, 2020 1:15:02 PM UTC."""

    end_time: RFC3339DateTime = Field(alias="endTime")
    """End time of the profile that was used by this analysis. This is specified using the ISO 8601 format. For example,
    2020-06-01T13:15:02.001Z represents 1 millisecond past June 1, 2020 1:15:02 PM UTC."""


class RecommendationDict(TypedDict):
    all_matches_count: int
    all_matches_sum: float
    pattern: PatternDict
    top_matches: list[MatchDict]
    start_time: RFC3339DateTime
    end_time: RFC3339DateTime
