from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .agent_orchestration_config import AgentOrchestrationConfig, AgentOrchestrationConfigDict


class ProfilingGroupsRequest(SdkBaseModel):
    profiling_group_name: str = Field(alias="profilingGroupName")
    """The name of the profiling group to create."""

    compute_platform: Optional[str] = Field(default=UNSET, alias="computePlatform")
    """The compute platform of the profiling group. Use AWSLambda if your application runs on AWS Lambda. Use Default if
    your application runs on a compute platform that is not AWS Lambda, such an Amazon EC2 instance, an on-premises
    server, or a different platform. If not specified, Default is used."""

    agent_orchestration_config: Optional[AgentOrchestrationConfig] = Field(
        default=UNSET, alias="agentOrchestrationConfig"
    )
    tags: Optional[dict[str, str]] = UNSET
    """A list of tags to add to the created profiling group."""


class ProfilingGroupsRequestDict(TypedDict):
    profiling_group_name: str
    compute_platform: NotRequired[str]
    agent_orchestration_config: NotRequired[AgentOrchestrationConfigDict]
    tags: NotRequired[dict[str, str]]
