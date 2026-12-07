from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    RFC3339DateTime,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.get_findings_report_account_summary_error import (
    GetFindingsReportAccountSummaryErrorBody,
    get_findings_report_account_summary_error_mapper,
)
from ..errors.get_recommendations_error import GetRecommendationsErrorBody, get_recommendations_error_mapper
from ..errors.list_findings_reports_error import ListFindingsReportsErrorBody, list_findings_reports_error_mapper
from ..errors.submit_feedback_error import SubmitFeedbackErrorBody, submit_feedback_error_mapper
from ..models.get_findings_report_account_summary_response import GetFindingsReportAccountSummaryResponse
from ..models.get_recommendations_response import GetRecommendationsResponse
from ..models.internal_profiling_groups_anomalies_feedback_request import (
    InternalProfilingGroupsAnomaliesFeedbackRequest,
    InternalProfilingGroupsAnomaliesFeedbackRequestDict,
)
from ..models.list_findings_reports_response import ListFindingsReportsResponse
from ..server.server import Server


class Internal:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = InternalWithRawResponse(client, server, auth)

    def get_findings_report_account_summary(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        daily_reports_only: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetFindingsReportAccountSummaryResponse:
        """Returns a list of FindingsReportSummary objects that contain analysis results for all profiling groups in
        your AWS account.

        Args:
            next_token: The nextToken value returned from a previous paginated GetFindingsReportAccountSummary request
                where maxResults was used and the results exceeded the value of that parameter. Pagination continues
                from the end of the previous results that returned the nextToken value. This token should be treated as
                an opaque identifier that is only used to retrieve the next items in a list and not for other
                programmatic purposes.
            max_results: The maximum number of results returned by GetFindingsReportAccountSummary in paginated output.
                When this parameter is used, GetFindingsReportAccountSummary only returns maxResults results in a single
                page along with a nextToken response element. The remaining results of the initial request can be seen
                by sending another GetFindingsReportAccountSummary request with the returned nextToken value.
            daily_reports_only: A Boolean value indicating whether to only return reports from daily profiles. If set to
                True, only analysis data from daily profiles is returned. If set to False, analysis data is returned
                from smaller time windows (for example, one hour).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_findings_report_account_summary(
                next_token=next_token,
                max_results=max_results,
                daily_reports_only=daily_reports_only,
                request_options=request_options,
            ),
        )

    def get_recommendations(
        self,
        profiling_group_name: str,
        start_time: RFC3339DateTime,
        end_time: RFC3339DateTime,
        *,
        locale: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetRecommendationsResponse:
        """Returns a list of Recommendation objects that contain recommendations for a profiling group for a given time
        period. A list of Anomaly objects that contains details about anomalies detected in the profiling group for the
        same time period is also returned.

        Args:
            profiling_group_name: The name of the profiling group to get analysis data about.
            start_time: The end time of the profile to get analysis data about. You must specify startTime and endTime.
                This is specified using the ISO 8601 format. For example, 2020-06-01T13:15:02.001Z represents 1
                millisecond past June 1, 2020 1:15:02 PM UTC.
            end_time: The start time of the profile to get analysis data about. You must specify startTime and endTime.
                This is specified using the ISO 8601 format. For example, 2020-06-01T13:15:02.001Z represents 1
                millisecond past June 1, 2020 1:15:02 PM UTC.
            locale: The language used to provide analysis. Specify using a string that is one of the following BCP 47
                language codes. de-DE - German, Germany en-GB - English, United Kingdom en-US - English, United States
                es-ES - Spanish, Spain fr-FR - French, France it-IT - Italian, Italy ja-JP - Japanese, Japan ko-KR -
                Korean, Republic of Korea pt-BR - Portugese, Brazil zh-CN - Chinese, China zh-TW - Chinese, Taiwan
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ValidationException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_recommendations(
                profiling_group_name, start_time, end_time, locale=locale, request_options=request_options
            ),
        )

    def list_findings_reports(
        self,
        profiling_group_name: str,
        start_time: RFC3339DateTime,
        end_time: RFC3339DateTime,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        daily_reports_only: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListFindingsReportsResponse:
        """List the available reports for a given profiling group and time range.

        Args:
            profiling_group_name: The name of the profiling group from which to search for analysis data.
            start_time: The start time of the profile to get analysis data about. You must specify startTime and
                endTime. This is specified using the ISO 8601 format. For example, 2020-06-01T13:15:02.001Z represents 1
                millisecond past June 1, 2020 1:15:02 PM UTC.
            end_time: The end time of the profile to get analysis data about. You must specify startTime and endTime.
                This is specified using the ISO 8601 format. For example, 2020-06-01T13:15:02.001Z represents 1
                millisecond past June 1, 2020 1:15:02 PM UTC.
            next_token: The nextToken value returned from a previous paginated ListFindingsReportsRequest request where
                maxResults was used and the results exceeded the value of that parameter. Pagination continues from the
                end of the previous results that returned the nextToken value. This token should be treated as an opaque
                identifier that is only used to retrieve the next items in a list and not for other programmatic
                purposes.
            max_results: The maximum number of report results returned by ListFindingsReports in paginated output. When
                this parameter is used, ListFindingsReports only returns maxResults results in a single page along with
                a nextToken response element. The remaining results of the initial request can be seen by sending
                another ListFindingsReports request with the returned nextToken value.
            daily_reports_only: A Boolean value indicating whether to only return reports from daily profiles. If set to
                True, only analysis data from daily profiles is returned. If set to False, analysis data is returned
                from smaller time windows (for example, one hour).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ValidationException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_findings_reports(
                profiling_group_name,
                start_time,
                end_time,
                next_token=next_token,
                max_results=max_results,
                daily_reports_only=daily_reports_only,
                request_options=request_options,
            ),
        )

    def submit_feedback(
        self,
        profiling_group_name: str,
        anomaly_instance_id: str,
        *,
        body: (
            InternalProfilingGroupsAnomaliesFeedbackRequest | InternalProfilingGroupsAnomaliesFeedbackRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Sends feedback to CodeGuru Profiler about whether the anomaly detected by the analysis is useful or not.

        Args:
            profiling_group_name: The name of the profiling group that is associated with the analysis data.
            anomaly_instance_id: The universally unique identifier (UUID) of the AnomalyInstance object that is included
                in the analysis data.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ValidationException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.submit_feedback(
                profiling_group_name, anomaly_instance_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> InternalWithRawResponse:
        return self._with_raw_response


class AsyncInternal:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncInternalWithRawResponse(client, server, auth)

    async def get_findings_report_account_summary(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        daily_reports_only: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetFindingsReportAccountSummaryResponse:
        """Returns a list of FindingsReportSummary objects that contain analysis results for all profiling groups in
        your AWS account.

        Args:
            next_token: The nextToken value returned from a previous paginated GetFindingsReportAccountSummary request
                where maxResults was used and the results exceeded the value of that parameter. Pagination continues
                from the end of the previous results that returned the nextToken value. This token should be treated as
                an opaque identifier that is only used to retrieve the next items in a list and not for other
                programmatic purposes.
            max_results: The maximum number of results returned by GetFindingsReportAccountSummary in paginated output.
                When this parameter is used, GetFindingsReportAccountSummary only returns maxResults results in a single
                page along with a nextToken response element. The remaining results of the initial request can be seen
                by sending another GetFindingsReportAccountSummary request with the returned nextToken value.
            daily_reports_only: A Boolean value indicating whether to only return reports from daily profiles. If set to
                True, only analysis data from daily profiles is returned. If set to False, analysis data is returned
                from smaller time windows (for example, one hour).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_findings_report_account_summary(
                next_token=next_token,
                max_results=max_results,
                daily_reports_only=daily_reports_only,
                request_options=request_options,
            ),
        )

    async def get_recommendations(
        self,
        profiling_group_name: str,
        start_time: RFC3339DateTime,
        end_time: RFC3339DateTime,
        *,
        locale: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetRecommendationsResponse:
        """Returns a list of Recommendation objects that contain recommendations for a profiling group for a given time
        period. A list of Anomaly objects that contains details about anomalies detected in the profiling group for the
        same time period is also returned.

        Args:
            profiling_group_name: The name of the profiling group to get analysis data about.
            start_time: The end time of the profile to get analysis data about. You must specify startTime and endTime.
                This is specified using the ISO 8601 format. For example, 2020-06-01T13:15:02.001Z represents 1
                millisecond past June 1, 2020 1:15:02 PM UTC.
            end_time: The start time of the profile to get analysis data about. You must specify startTime and endTime.
                This is specified using the ISO 8601 format. For example, 2020-06-01T13:15:02.001Z represents 1
                millisecond past June 1, 2020 1:15:02 PM UTC.
            locale: The language used to provide analysis. Specify using a string that is one of the following BCP 47
                language codes. de-DE - German, Germany en-GB - English, United Kingdom en-US - English, United States
                es-ES - Spanish, Spain fr-FR - French, France it-IT - Italian, Italy ja-JP - Japanese, Japan ko-KR -
                Korean, Republic of Korea pt-BR - Portugese, Brazil zh-CN - Chinese, China zh-TW - Chinese, Taiwan
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ValidationException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_recommendations(
                profiling_group_name, start_time, end_time, locale=locale, request_options=request_options
            ),
        )

    async def list_findings_reports(
        self,
        profiling_group_name: str,
        start_time: RFC3339DateTime,
        end_time: RFC3339DateTime,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        daily_reports_only: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListFindingsReportsResponse:
        """List the available reports for a given profiling group and time range.

        Args:
            profiling_group_name: The name of the profiling group from which to search for analysis data.
            start_time: The start time of the profile to get analysis data about. You must specify startTime and
                endTime. This is specified using the ISO 8601 format. For example, 2020-06-01T13:15:02.001Z represents 1
                millisecond past June 1, 2020 1:15:02 PM UTC.
            end_time: The end time of the profile to get analysis data about. You must specify startTime and endTime.
                This is specified using the ISO 8601 format. For example, 2020-06-01T13:15:02.001Z represents 1
                millisecond past June 1, 2020 1:15:02 PM UTC.
            next_token: The nextToken value returned from a previous paginated ListFindingsReportsRequest request where
                maxResults was used and the results exceeded the value of that parameter. Pagination continues from the
                end of the previous results that returned the nextToken value. This token should be treated as an opaque
                identifier that is only used to retrieve the next items in a list and not for other programmatic
                purposes.
            max_results: The maximum number of report results returned by ListFindingsReports in paginated output. When
                this parameter is used, ListFindingsReports only returns maxResults results in a single page along with
                a nextToken response element. The remaining results of the initial request can be seen by sending
                another ListFindingsReports request with the returned nextToken value.
            daily_reports_only: A Boolean value indicating whether to only return reports from daily profiles. If set to
                True, only analysis data from daily profiles is returned. If set to False, analysis data is returned
                from smaller time windows (for example, one hour).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ValidationException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_findings_reports(
                profiling_group_name,
                start_time,
                end_time,
                next_token=next_token,
                max_results=max_results,
                daily_reports_only=daily_reports_only,
                request_options=request_options,
            ),
        )

    async def submit_feedback(
        self,
        profiling_group_name: str,
        anomaly_instance_id: str,
        *,
        body: (
            InternalProfilingGroupsAnomaliesFeedbackRequest | InternalProfilingGroupsAnomaliesFeedbackRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Sends feedback to CodeGuru Profiler about whether the anomaly detected by the analysis is useful or not.

        Args:
            profiling_group_name: The name of the profiling group that is associated with the analysis data.
            anomaly_instance_id: The universally unique identifier (UUID) of the AnomalyInstance object that is included
                in the analysis data.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ValidationException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.submit_feedback(
                profiling_group_name, anomaly_instance_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncInternalWithRawResponse:
        return self._with_raw_response


class InternalWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_findings_report_account_summary(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        daily_reports_only: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetFindingsReportAccountSummaryResponse, GetFindingsReportAccountSummaryErrorBody]:
        """Returns a list of FindingsReportSummary objects that contain analysis results for all profiling groups in
        your AWS account.

        Args:
            next_token: The nextToken value returned from a previous paginated GetFindingsReportAccountSummary request
                where maxResults was used and the results exceeded the value of that parameter. Pagination continues
                from the end of the previous results that returned the nextToken value. This token should be treated as
                an opaque identifier that is only used to retrieve the next items in a list and not for other
                programmatic purposes.
            max_results: The maximum number of results returned by GetFindingsReportAccountSummary in paginated output.
                When this parameter is used, GetFindingsReportAccountSummary only returns maxResults results in a single
                page along with a nextToken response element. The remaining results of the initial request can be seen
                by sending another GetFindingsReportAccountSummary request with the returned nextToken value.
            daily_reports_only: A Boolean value indicating whether to only return reports from daily profiles. If set to
                True, only analysis data from daily profiles is returned. If set to False, analysis data is returned
                from smaller time windows (for example, one hour).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/internal/findingsReports"),
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[bool | None]("dailyReportsOnly", daily_reports_only),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetFindingsReportAccountSummaryResponse],
            error_mapper=get_findings_report_account_summary_error_mapper,
            request_options=request_options,
        )

    def get_recommendations(
        self,
        profiling_group_name: str,
        start_time: RFC3339DateTime,
        end_time: RFC3339DateTime,
        *,
        locale: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetRecommendationsResponse, GetRecommendationsErrorBody]:
        """Returns a list of Recommendation objects that contain recommendations for a profiling group for a given time
        period. A list of Anomaly objects that contains details about anomalies detected in the profiling group for the
        same time period is also returned.

        Args:
            profiling_group_name: The name of the profiling group to get analysis data about.
            start_time: The end time of the profile to get analysis data about. You must specify startTime and endTime.
                This is specified using the ISO 8601 format. For example, 2020-06-01T13:15:02.001Z represents 1
                millisecond past June 1, 2020 1:15:02 PM UTC.
            end_time: The start time of the profile to get analysis data about. You must specify startTime and endTime.
                This is specified using the ISO 8601 format. For example, 2020-06-01T13:15:02.001Z represents 1
                millisecond past June 1, 2020 1:15:02 PM UTC.
            locale: The language used to provide analysis. Specify using a string that is one of the following BCP 47
                language codes. de-DE - German, Germany en-GB - English, United Kingdom en-US - English, United States
                es-ES - Spanish, Spain fr-FR - French, France it-IT - Italian, Italy ja-JP - Japanese, Japan ko-KR -
                Korean, Republic of Korea pt-BR - Portugese, Brazil zh-CN - Chinese, China zh-TW - Chinese, Taiwan
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/internal/profilingGroups/{profilingGroupName}/recommendations"),
            path_params=[param[str]("profilingGroupName", profiling_group_name)],
            query_params=[
                param[RFC3339DateTime]("startTime", start_time),
                param[RFC3339DateTime]("endTime", end_time),
                param[str | None]("locale", locale),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetRecommendationsResponse],
            error_mapper=get_recommendations_error_mapper,
            request_options=request_options,
        )

    def list_findings_reports(
        self,
        profiling_group_name: str,
        start_time: RFC3339DateTime,
        end_time: RFC3339DateTime,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        daily_reports_only: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListFindingsReportsResponse, ListFindingsReportsErrorBody]:
        """List the available reports for a given profiling group and time range.

        Args:
            profiling_group_name: The name of the profiling group from which to search for analysis data.
            start_time: The start time of the profile to get analysis data about. You must specify startTime and
                endTime. This is specified using the ISO 8601 format. For example, 2020-06-01T13:15:02.001Z represents 1
                millisecond past June 1, 2020 1:15:02 PM UTC.
            end_time: The end time of the profile to get analysis data about. You must specify startTime and endTime.
                This is specified using the ISO 8601 format. For example, 2020-06-01T13:15:02.001Z represents 1
                millisecond past June 1, 2020 1:15:02 PM UTC.
            next_token: The nextToken value returned from a previous paginated ListFindingsReportsRequest request where
                maxResults was used and the results exceeded the value of that parameter. Pagination continues from the
                end of the previous results that returned the nextToken value. This token should be treated as an opaque
                identifier that is only used to retrieve the next items in a list and not for other programmatic
                purposes.
            max_results: The maximum number of report results returned by ListFindingsReports in paginated output. When
                this parameter is used, ListFindingsReports only returns maxResults results in a single page along with
                a nextToken response element. The remaining results of the initial request can be seen by sending
                another ListFindingsReports request with the returned nextToken value.
            daily_reports_only: A Boolean value indicating whether to only return reports from daily profiles. If set to
                True, only analysis data from daily profiles is returned. If set to False, analysis data is returned
                from smaller time windows (for example, one hour).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/internal/profilingGroups/{profilingGroupName}/findingsReports"),
            path_params=[param[str]("profilingGroupName", profiling_group_name)],
            query_params=[
                param[RFC3339DateTime]("startTime", start_time),
                param[RFC3339DateTime]("endTime", end_time),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[bool | None]("dailyReportsOnly", daily_reports_only),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListFindingsReportsResponse],
            error_mapper=list_findings_reports_error_mapper,
            request_options=request_options,
        )

    def submit_feedback(
        self,
        profiling_group_name: str,
        anomaly_instance_id: str,
        *,
        body: (
            InternalProfilingGroupsAnomaliesFeedbackRequest | InternalProfilingGroupsAnomaliesFeedbackRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], SubmitFeedbackErrorBody]:
        """Sends feedback to CodeGuru Profiler about whether the anomaly detected by the analysis is useful or not.

        Args:
            profiling_group_name: The name of the profiling group that is associated with the analysis data.
            anomaly_instance_id: The universally unique identifier (UUID) of the AnomalyInstance object that is included
                in the analysis data.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/internal/profilingGroups/{profilingGroupName}/anomalies/{anomalyInstanceId}/feedback"
            ),
            path_params=[
                param[str]("profilingGroupName", profiling_group_name),
                param[str]("anomalyInstanceId", anomaly_instance_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    InternalProfilingGroupsAnomaliesFeedbackRequest
                    | InternalProfilingGroupsAnomaliesFeedbackRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=submit_feedback_error_mapper,
            request_options=request_options,
        )


class AsyncInternalWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_findings_report_account_summary(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        daily_reports_only: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetFindingsReportAccountSummaryResponse, GetFindingsReportAccountSummaryErrorBody]:
        """Returns a list of FindingsReportSummary objects that contain analysis results for all profiling groups in
        your AWS account.

        Args:
            next_token: The nextToken value returned from a previous paginated GetFindingsReportAccountSummary request
                where maxResults was used and the results exceeded the value of that parameter. Pagination continues
                from the end of the previous results that returned the nextToken value. This token should be treated as
                an opaque identifier that is only used to retrieve the next items in a list and not for other
                programmatic purposes.
            max_results: The maximum number of results returned by GetFindingsReportAccountSummary in paginated output.
                When this parameter is used, GetFindingsReportAccountSummary only returns maxResults results in a single
                page along with a nextToken response element. The remaining results of the initial request can be seen
                by sending another GetFindingsReportAccountSummary request with the returned nextToken value.
            daily_reports_only: A Boolean value indicating whether to only return reports from daily profiles. If set to
                True, only analysis data from daily profiles is returned. If set to False, analysis data is returned
                from smaller time windows (for example, one hour).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/internal/findingsReports"),
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[bool | None]("dailyReportsOnly", daily_reports_only),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetFindingsReportAccountSummaryResponse],
            error_mapper=get_findings_report_account_summary_error_mapper,
            request_options=request_options,
        )

    async def get_recommendations(
        self,
        profiling_group_name: str,
        start_time: RFC3339DateTime,
        end_time: RFC3339DateTime,
        *,
        locale: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetRecommendationsResponse, GetRecommendationsErrorBody]:
        """Returns a list of Recommendation objects that contain recommendations for a profiling group for a given time
        period. A list of Anomaly objects that contains details about anomalies detected in the profiling group for the
        same time period is also returned.

        Args:
            profiling_group_name: The name of the profiling group to get analysis data about.
            start_time: The end time of the profile to get analysis data about. You must specify startTime and endTime.
                This is specified using the ISO 8601 format. For example, 2020-06-01T13:15:02.001Z represents 1
                millisecond past June 1, 2020 1:15:02 PM UTC.
            end_time: The start time of the profile to get analysis data about. You must specify startTime and endTime.
                This is specified using the ISO 8601 format. For example, 2020-06-01T13:15:02.001Z represents 1
                millisecond past June 1, 2020 1:15:02 PM UTC.
            locale: The language used to provide analysis. Specify using a string that is one of the following BCP 47
                language codes. de-DE - German, Germany en-GB - English, United Kingdom en-US - English, United States
                es-ES - Spanish, Spain fr-FR - French, France it-IT - Italian, Italy ja-JP - Japanese, Japan ko-KR -
                Korean, Republic of Korea pt-BR - Portugese, Brazil zh-CN - Chinese, China zh-TW - Chinese, Taiwan
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/internal/profilingGroups/{profilingGroupName}/recommendations"),
            path_params=[param[str]("profilingGroupName", profiling_group_name)],
            query_params=[
                param[RFC3339DateTime]("startTime", start_time),
                param[RFC3339DateTime]("endTime", end_time),
                param[str | None]("locale", locale),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetRecommendationsResponse],
            error_mapper=get_recommendations_error_mapper,
            request_options=request_options,
        )

    async def list_findings_reports(
        self,
        profiling_group_name: str,
        start_time: RFC3339DateTime,
        end_time: RFC3339DateTime,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        daily_reports_only: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListFindingsReportsResponse, ListFindingsReportsErrorBody]:
        """List the available reports for a given profiling group and time range.

        Args:
            profiling_group_name: The name of the profiling group from which to search for analysis data.
            start_time: The start time of the profile to get analysis data about. You must specify startTime and
                endTime. This is specified using the ISO 8601 format. For example, 2020-06-01T13:15:02.001Z represents 1
                millisecond past June 1, 2020 1:15:02 PM UTC.
            end_time: The end time of the profile to get analysis data about. You must specify startTime and endTime.
                This is specified using the ISO 8601 format. For example, 2020-06-01T13:15:02.001Z represents 1
                millisecond past June 1, 2020 1:15:02 PM UTC.
            next_token: The nextToken value returned from a previous paginated ListFindingsReportsRequest request where
                maxResults was used and the results exceeded the value of that parameter. Pagination continues from the
                end of the previous results that returned the nextToken value. This token should be treated as an opaque
                identifier that is only used to retrieve the next items in a list and not for other programmatic
                purposes.
            max_results: The maximum number of report results returned by ListFindingsReports in paginated output. When
                this parameter is used, ListFindingsReports only returns maxResults results in a single page along with
                a nextToken response element. The remaining results of the initial request can be seen by sending
                another ListFindingsReports request with the returned nextToken value.
            daily_reports_only: A Boolean value indicating whether to only return reports from daily profiles. If set to
                True, only analysis data from daily profiles is returned. If set to False, analysis data is returned
                from smaller time windows (for example, one hour).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/internal/profilingGroups/{profilingGroupName}/findingsReports"),
            path_params=[param[str]("profilingGroupName", profiling_group_name)],
            query_params=[
                param[RFC3339DateTime]("startTime", start_time),
                param[RFC3339DateTime]("endTime", end_time),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[bool | None]("dailyReportsOnly", daily_reports_only),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListFindingsReportsResponse],
            error_mapper=list_findings_reports_error_mapper,
            request_options=request_options,
        )

    async def submit_feedback(
        self,
        profiling_group_name: str,
        anomaly_instance_id: str,
        *,
        body: (
            InternalProfilingGroupsAnomaliesFeedbackRequest | InternalProfilingGroupsAnomaliesFeedbackRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], SubmitFeedbackErrorBody]:
        """Sends feedback to CodeGuru Profiler about whether the anomaly detected by the analysis is useful or not.

        Args:
            profiling_group_name: The name of the profiling group that is associated with the analysis data.
            anomaly_instance_id: The universally unique identifier (UUID) of the AnomalyInstance object that is included
                in the analysis data.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/internal/profilingGroups/{profilingGroupName}/anomalies/{anomalyInstanceId}/feedback"
            ),
            path_params=[
                param[str]("profilingGroupName", profiling_group_name),
                param[str]("anomalyInstanceId", anomaly_instance_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    InternalProfilingGroupsAnomaliesFeedbackRequest
                    | InternalProfilingGroupsAnomaliesFeedbackRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=submit_feedback_error_mapper,
            request_options=request_options,
        )
