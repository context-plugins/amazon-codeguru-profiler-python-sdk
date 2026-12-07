from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetPolicyResponse(SdkBaseModel):
    policy: str
    """The JSON-formatted resource-based policy attached to the ProfilingGroup."""

    revision_id: str = Field(alias="revisionId")
    """A unique identifier for the current revision of the returned policy."""


class GetPolicyResponseDict(TypedDict):
    policy: str
    revision_id: str
