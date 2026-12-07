from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ThrottlingException(SdkBaseModel):
    message: str


class ThrottlingExceptionDict(TypedDict):
    message: str
