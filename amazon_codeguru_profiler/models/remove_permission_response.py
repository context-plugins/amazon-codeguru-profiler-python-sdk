from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RemovePermissionResponse(SdkBaseModel):
    policy: str
    """The JSON-formatted resource-based policy on the profiling group after the specified permissions were removed."""

    revision_id: str = Field(alias="revisionId")
    """A universally unique identifier (UUID) for the revision of the resource-based policy after the specified
    permissions were removed. The updated JSON-formatted policy is in the policy element of the response."""


class RemovePermissionResponseDict(TypedDict):
    policy: str
    revision_id: str
