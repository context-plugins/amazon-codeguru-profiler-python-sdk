from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .findings_report_summary import FindingsReportSummary, FindingsReportSummaryDict


class ListFindingsReportsResponse(SdkBaseModel):
    findings_report_summaries: list[FindingsReportSummary] = Field(alias="findingsReportSummaries")
    """The list of analysis results summaries."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken value to include in a future ListFindingsReports request. When the results of a ListFindingsReports
    request exceed maxResults, this value can be used to retrieve the next page of results. This value is null when
    there are no more results to return."""


class ListFindingsReportsResponseDict(TypedDict):
    findings_report_summaries: list[FindingsReportSummaryDict]
    next_token: NotRequired[str]
