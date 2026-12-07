from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ProfilingGroupsPolicyRequest(SdkBaseModel):
    principals: list[str]
    """A list ARNs for the roles and users you want to grant access to the profiling group. Wildcards are not are
    supported in the ARNs."""

    revision_id: Optional[str] = Field(default=UNSET, alias="revisionId")
    """A universally unique identifier (UUID) for the revision of the policy you are adding to the profiling group. Do
    not specify this when you add permissions to a profiling group for the first time. If a policy already exists on the
    profiling group, you must specify the revisionId."""


class ProfilingGroupsPolicyRequestDict(TypedDict):
    principals: list[str]
    revision_id: NotRequired[str]
