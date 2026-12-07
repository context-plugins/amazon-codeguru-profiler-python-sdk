from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ConflictException(SdkBaseModel):
    message: str


class ConflictExceptionDict(TypedDict):
    message: str
