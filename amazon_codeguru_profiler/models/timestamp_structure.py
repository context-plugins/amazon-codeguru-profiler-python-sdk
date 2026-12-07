from __future__ import annotations

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class TimestampStructure(SdkBaseModel):
    value: RFC3339DateTime
    """A Timestamp. This is specified using the ISO 8601 format. For example, 2020-06-01T13:15:02.001Z represents 1
    millisecond past June 1, 2020 1:15:02 PM UTC."""


class TimestampStructureDict(TypedDict):
    value: RFC3339DateTime
