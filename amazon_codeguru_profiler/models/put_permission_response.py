from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PutPermissionResponse(SdkBaseModel):
    policy: str
    """The JSON-formatted resource-based policy on the profiling group that includes the added permissions."""

    revision_id: str = Field(alias="revisionId")
    """A universally unique identifier (UUID) for the revision of the resource-based policy that includes the added
    permissions. The JSON-formatted policy is in the policy element of the response."""


class PutPermissionResponseDict(TypedDict):
    policy: str
    revision_id: str
