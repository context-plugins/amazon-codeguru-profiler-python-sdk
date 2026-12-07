<!-- Generated file — do not edit; regenerated with the SDK. -->

# Internal — operations

Accessor: `client.internal` · Source: `amazon_codeguru_profiler/apis/internal.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.internal.get_findings_report_account_summary

- **Route**: `GET /internal/findingsReports`
- **Auth**: `sigv4`
- **Signature**: `def get_findings_report_account_summary(*, next_token: str | None = None, max_results: int | None = None, daily_reports_only: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults` · `daily_reports_only` — query `dailyReportsOnly`
- **Returns (parsed)**: `GetFindingsReportAccountSummaryResponse`
- **Returns (raw)**: `ApiResult[GetFindingsReportAccountSummaryResponse, GetFindingsReportAccountSummaryErrorBody]`
- **Error**: `GetFindingsReportAccountSummaryErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetFindingsReportAccountSummaryResponse` | `amazon_codeguru_profiler/models/get_findings_report_account_summary_response.py` |
| `GetFindingsReportAccountSummaryErrorBody` | `amazon_codeguru_profiler/errors/get_findings_report_account_summary_error.py` |
| `ValidationException` | `amazon_codeguru_profiler/models/validation_exception.py` |
| `ThrottlingException` | `amazon_codeguru_profiler/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeguru_profiler/models/internal_server_exception.py` |

### client.internal.get_recommendations

- **Route**: `GET /internal/profilingGroups/{profilingGroupName}/recommendations`
- **Auth**: `sigv4`
- **Signature**: `def get_recommendations(profiling_group_name: str, start_time: RFC3339DateTime, end_time: RFC3339DateTime, *, locale: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `profiling_group_name`, `start_time`, `end_time`
- **Params**: `profiling_group_name` — path `profilingGroupName` · `start_time` — query `startTime` · `end_time` — query `endTime` · `locale` — query
- **Returns (parsed)**: `GetRecommendationsResponse`
- **Returns (raw)**: `ApiResult[GetRecommendationsResponse, GetRecommendationsErrorBody]`
- **Error**: `GetRecommendationsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetRecommendationsResponse` | `amazon_codeguru_profiler/models/get_recommendations_response.py` |
| `GetRecommendationsErrorBody` | `amazon_codeguru_profiler/errors/get_recommendations_error.py` |
| `ValidationException` | `amazon_codeguru_profiler/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_codeguru_profiler/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_codeguru_profiler/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeguru_profiler/models/internal_server_exception.py` |

### client.internal.list_findings_reports

- **Route**: `GET /internal/profilingGroups/{profilingGroupName}/findingsReports`
- **Auth**: `sigv4`
- **Signature**: `def list_findings_reports(profiling_group_name: str, start_time: RFC3339DateTime, end_time: RFC3339DateTime, *, next_token: str | None = None, max_results: int | None = None, daily_reports_only: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `profiling_group_name`, `start_time`, `end_time`
- **Params**: `profiling_group_name` — path `profilingGroupName` · `start_time` — query `startTime` · `end_time` — query `endTime` · `next_token` — query `nextToken` · `max_results` — query `maxResults` · `daily_reports_only` — query `dailyReportsOnly`
- **Returns (parsed)**: `ListFindingsReportsResponse`
- **Returns (raw)**: `ApiResult[ListFindingsReportsResponse, ListFindingsReportsErrorBody]`
- **Error**: `ListFindingsReportsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListFindingsReportsResponse` | `amazon_codeguru_profiler/models/list_findings_reports_response.py` |
| `ListFindingsReportsErrorBody` | `amazon_codeguru_profiler/errors/list_findings_reports_error.py` |
| `ValidationException` | `amazon_codeguru_profiler/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_codeguru_profiler/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_codeguru_profiler/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeguru_profiler/models/internal_server_exception.py` |

### client.internal.submit_feedback

- **Route**: `POST /internal/profilingGroups/{profilingGroupName}/anomalies/{anomalyInstanceId}/feedback`
- **Auth**: `sigv4`
- **Signature**: `def submit_feedback(profiling_group_name: str, anomaly_instance_id: str, *, body: InternalProfilingGroupsAnomaliesFeedbackRequest | InternalProfilingGroupsAnomaliesFeedbackRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `profiling_group_name`, `anomaly_instance_id`
- **Params**: `profiling_group_name` — path `profilingGroupName` · `anomaly_instance_id` — path `anomalyInstanceId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], SubmitFeedbackErrorBody]`
- **Error**: `SubmitFeedbackErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `InternalProfilingGroupsAnomaliesFeedbackRequest` | `amazon_codeguru_profiler/models/internal_profiling_groups_anomalies_feedback_request.py` |
| `InternalProfilingGroupsAnomaliesFeedbackRequestDict` | `amazon_codeguru_profiler/models/internal_profiling_groups_anomalies_feedback_request.py` |
| `SubmitFeedbackErrorBody` | `amazon_codeguru_profiler/errors/submit_feedback_error.py` |
| `ValidationException` | `amazon_codeguru_profiler/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_codeguru_profiler/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_codeguru_profiler/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeguru_profiler/models/internal_server_exception.py` |

