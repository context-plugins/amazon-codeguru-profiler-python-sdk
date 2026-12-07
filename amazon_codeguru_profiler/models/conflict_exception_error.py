from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ConflictExceptionError(SdkBaseModel):
    message: str


class ConflictExceptionErrorDict(TypedDict):
    message: str
