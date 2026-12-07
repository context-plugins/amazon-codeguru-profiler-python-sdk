from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .profile_time import ProfileTime, ProfileTimeDict


class ListProfileTimesResponse(SdkBaseModel):
    profile_times: list[ProfileTime] = Field(alias="profileTimes")
    """The list of start times of the available profiles for the aggregation period in the specified time range."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken value to include in a future ListProfileTimes request. When the results of a ListProfileTimes
    request exceed maxResults, this value can be used to retrieve the next page of results. This value is null when
    there are no more results to return."""


class ListProfileTimesResponseDict(TypedDict):
    profile_times: list[ProfileTimeDict]
    next_token: NotRequired[str]
