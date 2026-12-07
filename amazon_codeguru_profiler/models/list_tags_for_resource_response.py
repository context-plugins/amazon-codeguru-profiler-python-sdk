from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListTagsForResourceResponse(SdkBaseModel):
    tags: Optional[dict[str, str]] = UNSET
    """The list of tags assigned to the specified resource. This is the list of tags returned in the response."""


class ListTagsForResourceResponseDict(TypedDict):
    tags: NotRequired[dict[str, str]]
