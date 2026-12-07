from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ValidationExceptionError(SdkBaseModel):
    message: str


class ValidationExceptionErrorDict(TypedDict):
    message: str
