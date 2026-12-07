from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .profiling_group_description import ProfilingGroupDescription, ProfilingGroupDescriptionDict


class UpdateProfilingGroupResponse(SdkBaseModel):
    profiling_group: ProfilingGroupDescription = Field(alias="profilingGroup")


class UpdateProfilingGroupResponseDict(TypedDict):
    profiling_group: ProfilingGroupDescriptionDict
