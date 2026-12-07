from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ProfileTime(SdkBaseModel):
    start: Optional[RFC3339DateTime] = UNSET
    """The start time of a profile. It is specified using the ISO 8601 format. For example, 2020-06-01T13:15:02.001Z
    represents 1 millisecond past June 1, 2020 1:15:02 PM UTC."""


class ProfileTimeDict(TypedDict):
    start: NotRequired[RFC3339DateTime]
