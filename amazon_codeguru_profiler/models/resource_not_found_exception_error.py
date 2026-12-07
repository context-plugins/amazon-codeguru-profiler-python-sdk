from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ResourceNotFoundExceptionError(SdkBaseModel):
    message: str


class ResourceNotFoundExceptionErrorDict(TypedDict):
    message: str
