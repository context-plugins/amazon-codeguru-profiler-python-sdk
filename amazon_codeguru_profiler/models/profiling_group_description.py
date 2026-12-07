from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .agent_orchestration_config import AgentOrchestrationConfig, AgentOrchestrationConfigDict
from .profiling_status import ProfilingStatus, ProfilingStatusDict


class ProfilingGroupDescription(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the profiling group."""

    agent_orchestration_config: Optional[AgentOrchestrationConfig] = Field(
        default=UNSET, alias="agentOrchestrationConfig"
    )
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) identifying the profiling group resource."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The time when the profiling group was created. Specify using the ISO 8601 format. For example,
    2020-06-01T13:15:02.001Z represents 1 millisecond past June 1, 2020 1:15:02 PM UTC."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The date and time when the profiling group was last updated. Specify using the ISO 8601 format. For example,
    2020-06-01T13:15:02.001Z represents 1 millisecond past June 1, 2020 1:15:02 PM UTC."""

    profiling_status: Optional[ProfilingStatus] = Field(default=UNSET, alias="profilingStatus")
    compute_platform: Optional[str] = Field(default=UNSET, alias="computePlatform")
    """The compute platform of the profiling group. If it is set to AWSLambda, then the profiled application runs on AWS
    Lambda. If it is set to Default, then the profiled application runs on a compute platform that is not AWS Lambda,
    such an Amazon EC2 instance, an on-premises server, or a different platform. The default is Default."""

    tags: Optional[dict[str, str]] = UNSET
    """A list of the tags that belong to this profiling group."""


class ProfilingGroupDescriptionDict(TypedDict):
    name: NotRequired[str]
    agent_orchestration_config: NotRequired[AgentOrchestrationConfigDict]
    arn: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
    profiling_status: NotRequired[ProfilingStatusDict]
    compute_platform: NotRequired[str]
    tags: NotRequired[dict[str, str]]
