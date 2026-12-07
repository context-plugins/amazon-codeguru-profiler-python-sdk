from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ThrottlingExceptionError(SdkBaseModel):
    message: str


class ThrottlingExceptionErrorDict(TypedDict):
    message: str
