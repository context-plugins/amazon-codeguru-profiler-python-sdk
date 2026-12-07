from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .agent_configuration import AgentConfiguration, AgentConfigurationDict


class ConfigureAgentResponse(SdkBaseModel):
    configuration: AgentConfiguration


class ConfigureAgentResponseDict(TypedDict):
    configuration: AgentConfigurationDict
