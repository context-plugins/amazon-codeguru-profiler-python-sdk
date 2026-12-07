from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AgentConfiguration(SdkBaseModel):
    should_profile: bool = Field(alias="shouldProfile")
    """A Boolean that specifies whether the profiling agent collects profiling data or not. Set to true to enable
    profiling."""

    period_in_seconds: int = Field(alias="periodInSeconds")
    """How long a profiling agent should send profiling data using ConfigureAgent . For example, if this is set to 300,
    the profiling agent calls ConfigureAgent every 5 minutes to submit the profiled data collected during that
    period."""

    agent_parameters: Optional[dict[str, str]] = Field(default=UNSET, alias="agentParameters")
    """Parameters used by the profiler. The valid parameters are: MaxStackDepth - The maximum depth of the stacks in the
    code that is represented in the profile. For example, if CodeGuru Profiler finds a method A, which calls method B,
    which calls method C, which calls method D, then the depth is 4. If the maxDepth is set to 2, then the profiler
    evaluates A and B. MemoryUsageLimitPercent - The percentage of memory that is used by the profiler.
    MinimumTimeForReportingInMilliseconds - The minimum time in milliseconds between sending reports.
    ReportingIntervalInMilliseconds - The reporting interval in m"""


class AgentConfigurationDict(TypedDict):
    should_profile: bool
    period_in_seconds: int
    agent_parameters: NotRequired[dict[str, str]]
