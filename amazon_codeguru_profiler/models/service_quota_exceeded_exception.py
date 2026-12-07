from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ServiceQuotaExceededException(SdkBaseModel):
    message: str


class ServiceQuotaExceededExceptionDict(TypedDict):
    message: str
