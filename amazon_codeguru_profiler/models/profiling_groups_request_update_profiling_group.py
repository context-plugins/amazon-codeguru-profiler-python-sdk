from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .agent_orchestration_config import AgentOrchestrationConfig, AgentOrchestrationConfigDict


class ProfilingGroupsRequestUpdateProfilingGroup(SdkBaseModel):
    agent_orchestration_config: AgentOrchestrationConfig = Field(alias="agentOrchestrationConfig")


class ProfilingGroupsRequestUpdateProfilingGroupDict(TypedDict):
    agent_orchestration_config: AgentOrchestrationConfigDict
