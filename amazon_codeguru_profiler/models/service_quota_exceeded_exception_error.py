from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ServiceQuotaExceededExceptionError(SdkBaseModel):
    message: str


class ServiceQuotaExceededExceptionErrorDict(TypedDict):
    message: str
