from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .profiling_group_description import ProfilingGroupDescription, ProfilingGroupDescriptionDict


class ListProfilingGroupsResponse(SdkBaseModel):
    profiling_group_names: list[str] = Field(alias="profilingGroupNames")
    """A returned list of profiling group names. A list of the names is returned only if includeDescription is false,
    otherwise a list of ProfilingGroupDescription objects is returned."""

    profiling_groups: Optional[list[ProfilingGroupDescription]] = Field(default=UNSET, alias="profilingGroups")
    """A returned list ProfilingGroupDescription objects. A list of ProfilingGroupDescription objects is returned only
    if includeDescription is true, otherwise a list of profiling group names is returned."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken value to include in a future ListProfilingGroups request. When the results of a ListProfilingGroups
    request exceed maxResults, this value can be used to retrieve the next page of results. This value is null when
    there are no more results to return."""


class ListProfilingGroupsResponseDict(TypedDict):
    profiling_group_names: list[str]
    profiling_groups: NotRequired[list[ProfilingGroupDescriptionDict]]
    next_token: NotRequired[str]
