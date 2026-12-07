from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .findings_report_summary import FindingsReportSummary, FindingsReportSummaryDict


class GetFindingsReportAccountSummaryResponse(SdkBaseModel):
    report_summaries: list[FindingsReportSummary] = Field(alias="reportSummaries")
    """The return list of FindingsReportSummary objects taht contain summaries of analysis results for all profiling
    groups in your AWS account."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken value to include in a future GetFindingsReportAccountSummary request. When the results of a
    GetFindingsReportAccountSummary request exceed maxResults, this value can be used to retrieve the next page of
    results. This value is null when there are no more results to return."""


class GetFindingsReportAccountSummaryResponseDict(TypedDict):
    report_summaries: list[FindingsReportSummaryDict]
    next_token: NotRequired[str]
