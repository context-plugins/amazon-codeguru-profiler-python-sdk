from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ValidationException(SdkBaseModel):
    message: str


class ValidationExceptionDict(TypedDict):
    message: str
