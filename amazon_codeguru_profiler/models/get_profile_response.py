from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetProfileResponse(SdkBaseModel):
    profile: str
    """Information about the profile."""

    content_type: str = Field(alias="contentType")
    """The content type of the profile in the payload. It is either application/json or the default
    application/x-amzn-ion."""

    content_encoding: Optional[str] = Field(default=UNSET, alias="contentEncoding")
    """The content encoding of the profile."""


class GetProfileResponseDict(TypedDict):
    profile: str
    content_type: str
    content_encoding: NotRequired[str]
