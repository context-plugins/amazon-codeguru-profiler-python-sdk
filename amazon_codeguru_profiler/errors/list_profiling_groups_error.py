from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.internal_server_exception import InternalServerException
from ..models.throttling_exception import ThrottlingException

ListProfilingGroupsErrorBody: TypeAlias = ThrottlingException | InternalServerException | RawError


@dataclass(frozen=True, slots=True)
class _ListProfilingGroupsError:
    def map(self, status_code: int, content: bytes) -> ListProfilingGroupsErrorBody:
        match status_code:
            case 429:
                return decode_json[ThrottlingException](content)
            case 500:
                return decode_json[InternalServerException](content)
            case _:
                return RawError(status_code, content)


list_profiling_groups_error_mapper: Final[ErrorMapper[ListProfilingGroupsErrorBody]] = _ListProfilingGroupsError()
