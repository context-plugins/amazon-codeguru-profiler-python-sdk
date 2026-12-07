from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AgentOrchestrationConfig(SdkBaseModel):
    profiling_enabled: bool = Field(alias="profilingEnabled")
    """A Boolean that specifies whether the profiling agent collects profiling data or not. Set to true to enable
    profiling."""


class AgentOrchestrationConfigDict(TypedDict):
    profiling_enabled: bool
