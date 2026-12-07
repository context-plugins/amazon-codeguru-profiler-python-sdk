# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonCodeguruProfilerClient](amazon_codeguru_profiler/client.py)

## Internal

> Source: [Internal](amazon_codeguru_profiler/apis/internal.py)

<details>
<summary><code>def get_findings_report_account_summary(*, next_token: str | None = None, max_results: int | None = None, daily_reports_only: bool | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetFindingsReportAccountSummaryResponse, GetFindingsReportAccountSummaryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of FindingsReportSummary objects that contain analysis results for all profiling groups in your AWS account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.internal.with_raw_response.get_findings_report_account_summary()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetFindingsReportAccountSummaryResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetFindingsReportAccountSummaryErrorBody
```

**Async**

```python
result = await async_client.internal.with_raw_response.get_findings_report_account_summary()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetFindingsReportAccountSummaryResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetFindingsReportAccountSummaryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>next_token</code> | <code>str \| None</code> | The nextToken value returned from a previous paginated GetFindingsReportAccountSummary request where maxResults was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the nextToken value. This token should be treated as an opaque identifier that is only used to retrieve the next items in a list and not for other programmatic purposes.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results returned by GetFindingsReportAccountSummary in paginated output. When this parameter is used, GetFindingsReportAccountSummary only returns maxResults results in a single page along with a nextToken response element. The remaining results of the initial request can be seen by sending another GetFindingsReportAccountSummary request with the returned nextToken value.<br>**Default**: <code>None</code> |
| <code>daily_reports_only</code> | <code>bool \| None</code> | A Boolean value indicating whether to only return reports from daily profiles. If set to True, only analysis data from daily profiles is returned. If set to False, analysis data is returned from smaller time windows (for example, one hour).<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeguru_profiler/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeguru_profiler/core/results.py)&#91;[GetFindingsReportAccountSummaryResponse](amazon_codeguru_profiler/models/get_findings_report_account_summary_response.py), [GetFindingsReportAccountSummaryErrorBody](amazon_codeguru_profiler/errors/get_findings_report_account_summary_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetFindingsReportAccountSummaryResponse](amazon_codeguru_profiler/models/get_findings_report_account_summary_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetFindingsReportAccountSummaryErrorBody](amazon_codeguru_profiler/errors/get_findings_report_account_summary_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeguru_profiler/models/validation_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeguru_profiler/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeguru_profiler/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeguru_profiler/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_recommendations(profiling_group_name: str, start_time: RFC3339DateTime, end_time: RFC3339DateTime, *, locale: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetRecommendationsResponse, GetRecommendationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of Recommendation objects that contain recommendations for a profiling group for a given time period. A list of Anomaly objects that contains details about anomalies detected in the profiling group for the same time period is also returned.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.internal.with_raw_response.get_recommendations(
    "some example string",
    datetime(2024, 1, 15, 9, 30, 0, tzinfo=timezone.utc),
    datetime(2024, 1, 15, 9, 30, 0, tzinfo=timezone.utc),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetRecommendationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRecommendationsErrorBody
```

**Async**

```python
result = await async_client.internal.with_raw_response.get_recommendations(
    "some example string",
    datetime(2024, 1, 15, 9, 30, 0, tzinfo=timezone.utc),
    datetime(2024, 1, 15, 9, 30, 0, tzinfo=timezone.utc),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetRecommendationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRecommendationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>profiling_group_name</code> | <code>str</code> | The name of the profiling group to get analysis data about. |
| <code>start_time</code> | <code>RFC3339DateTime</code> | The end time of the profile to get analysis data about. You must specify startTime and endTime. This is specified using the ISO 8601 format. For example, 2020-06-01T13:15:02.001Z represents 1 millisecond past June 1, 2020 1:15:02 PM UTC. |
| <code>end_time</code> | <code>RFC3339DateTime</code> | The start time of the profile to get analysis data about. You must specify startTime and endTime. This is specified using the ISO 8601 format. For example, 2020-06-01T13:15:02.001Z represents 1 millisecond past June 1, 2020 1:15:02 PM UTC. |
| <code>locale</code> | <code>str \| None</code> | The language used to provide analysis. Specify using a string that is one of the following BCP 47 language codes. de-DE - German, Germany en-GB - English, United Kingdom en-US - English, United States es-ES - Spanish, Spain fr-FR - French, France it-IT - Italian, Italy ja-JP - Japanese, Japan ko-KR - Korean, Republic of Korea pt-BR - Portugese, Brazil zh-CN - Chinese, China zh-TW - Chinese, Taiwan<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeguru_profiler/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeguru_profiler/core/results.py)&#91;[GetRecommendationsResponse](amazon_codeguru_profiler/models/get_recommendations_response.py), [GetRecommendationsErrorBody](amazon_codeguru_profiler/errors/get_recommendations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetRecommendationsResponse](amazon_codeguru_profiler/models/get_recommendations_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetRecommendationsErrorBody](amazon_codeguru_profiler/errors/get_recommendations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeguru_profiler/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeguru_profiler/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeguru_profiler/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeguru_profiler/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeguru_profiler/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_findings_reports(profiling_group_name: str, start_time: RFC3339DateTime, end_time: RFC3339DateTime, *, next_token: str | None = None, max_results: int | None = None, daily_reports_only: bool | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListFindingsReportsResponse, ListFindingsReportsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List the available reports for a given profiling group and time range.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.internal.with_raw_response.list_findings_reports(
    "some example string",
    datetime(2024, 1, 15, 9, 30, 0, tzinfo=timezone.utc),
    datetime(2024, 1, 15, 9, 30, 0, tzinfo=timezone.utc),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListFindingsReportsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListFindingsReportsErrorBody
```

**Async**

```python
result = await async_client.internal.with_raw_response.list_findings_reports(
    "some example string",
    datetime(2024, 1, 15, 9, 30, 0, tzinfo=timezone.utc),
    datetime(2024, 1, 15, 9, 30, 0, tzinfo=timezone.utc),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListFindingsReportsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListFindingsReportsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>profiling_group_name</code> | <code>str</code> | The name of the profiling group from which to search for analysis data. |
| <code>start_time</code> | <code>RFC3339DateTime</code> | The start time of the profile to get analysis data about. You must specify startTime and endTime. This is specified using the ISO 8601 format. For example, 2020-06-01T13:15:02.001Z represents 1 millisecond past June 1, 2020 1:15:02 PM UTC. |
| <code>end_time</code> | <code>RFC3339DateTime</code> | The end time of the profile to get analysis data about. You must specify startTime and endTime. This is specified using the ISO 8601 format. For example, 2020-06-01T13:15:02.001Z represents 1 millisecond past June 1, 2020 1:15:02 PM UTC. |
| <code>next_token</code> | <code>str \| None</code> | The nextToken value returned from a previous paginated ListFindingsReportsRequest request where maxResults was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the nextToken value. This token should be treated as an opaque identifier that is only used to retrieve the next items in a list and not for other programmatic purposes.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of report results returned by ListFindingsReports in paginated output. When this parameter is used, ListFindingsReports only returns maxResults results in a single page along with a nextToken response element. The remaining results of the initial request can be seen by sending another ListFindingsReports request with the returned nextToken value.<br>**Default**: <code>None</code> |
| <code>daily_reports_only</code> | <code>bool \| None</code> | A Boolean value indicating whether to only return reports from daily profiles. If set to True, only analysis data from daily profiles is returned. If set to False, analysis data is returned from smaller time windows (for example, one hour).<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeguru_profiler/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeguru_profiler/core/results.py)&#91;[ListFindingsReportsResponse](amazon_codeguru_profiler/models/list_findings_reports_response.py), [ListFindingsReportsErrorBody](amazon_codeguru_profiler/errors/list_findings_reports_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListFindingsReportsResponse](amazon_codeguru_profiler/models/list_findings_reports_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListFindingsReportsErrorBody](amazon_codeguru_profiler/errors/list_findings_reports_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeguru_profiler/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeguru_profiler/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeguru_profiler/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeguru_profiler/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeguru_profiler/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def submit_feedback(profiling_group_name: str, anomaly_instance_id: str, *, body: InternalProfilingGroupsAnomaliesFeedbackRequest | InternalProfilingGroupsAnomaliesFeedbackRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], SubmitFeedbackErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sends feedback to CodeGuru Profiler about whether the anomaly detected by the analysis is useful or not.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.internal.with_raw_response.submit_feedback("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SubmitFeedbackErrorBody
```

**Async**

```python
result = await async_client.internal.with_raw_response.submit_feedback("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SubmitFeedbackErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>profiling_group_name</code> | <code>str</code> | The name of the profiling group that is associated with the analysis data. |
| <code>anomaly_instance_id</code> | <code>str</code> | The universally unique identifier (UUID) of the AnomalyInstance object that is included in the analysis data. |
| <code>body</code> | <code>[InternalProfilingGroupsAnomaliesFeedbackRequest](amazon_codeguru_profiler/models/internal_profiling_groups_anomalies_feedback_request.py) \| [InternalProfilingGroupsAnomaliesFeedbackRequestDict](amazon_codeguru_profiler/models/internal_profiling_groups_anomalies_feedback_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeguru_profiler/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeguru_profiler/core/results.py)&#91;dict&#91;str, Any&#93;, [SubmitFeedbackErrorBody](amazon_codeguru_profiler/errors/submit_feedback_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[SubmitFeedbackErrorBody](amazon_codeguru_profiler/errors/submit_feedback_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeguru_profiler/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeguru_profiler/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeguru_profiler/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeguru_profiler/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeguru_profiler/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ProfilingGroups

> Source: [ProfilingGroups](amazon_codeguru_profiler/apis/profiling_groups.py)

<details>
<summary><code>def add_notification_channels(profiling_group_name: str, *, body: ProfilingGroupsNotificationConfigurationRequest | ProfilingGroupsNotificationConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AddNotificationChannelsResponse, AddNotificationChannelsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Add up to 2 anomaly notifications channels for a profiling group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.profiling_groups.with_raw_response.add_notification_channels("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AddNotificationChannelsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddNotificationChannelsErrorBody
```

**Async**

```python
result = await async_client.profiling_groups.with_raw_response.add_notification_channels("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AddNotificationChannelsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddNotificationChannelsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>profiling_group_name</code> | <code>str</code> | The name of the profiling group that we are setting up notifications for. |
| <code>body</code> | <code>[ProfilingGroupsNotificationConfigurationRequest](amazon_codeguru_profiler/models/profiling_groups_notification_configuration_request.py) \| [ProfilingGroupsNotificationConfigurationRequestDict](amazon_codeguru_profiler/models/profiling_groups_notification_configuration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeguru_profiler/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeguru_profiler/core/results.py)&#91;[AddNotificationChannelsResponse](amazon_codeguru_profiler/models/add_notification_channels_response.py), [AddNotificationChannelsErrorBody](amazon_codeguru_profiler/errors/add_notification_channels_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AddNotificationChannelsResponse](amazon_codeguru_profiler/models/add_notification_channels_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[AddNotificationChannelsErrorBody](amazon_codeguru_profiler/errors/add_notification_channels_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeguru_profiler/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codeguru_profiler/models/service_quota_exceeded_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeguru_profiler/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codeguru_profiler/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeguru_profiler/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeguru_profiler/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeguru_profiler/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_get_frame_metric_data(profiling_group_name: str, *, start_time: RFC3339DateTime | None = None, end_time: RFC3339DateTime | None = None, period: str | None = None, target_resolution: str | None = None, body: ProfilingGroupsFramesMetricsRequest | ProfilingGroupsFramesMetricsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[BatchGetFrameMetricDataResponse, BatchGetFrameMetricDataErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the time series of values for a requested list of frame metrics from a time period.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.profiling_groups.with_raw_response.batch_get_frame_metric_data("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchGetFrameMetricDataResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetFrameMetricDataErrorBody
```

**Async**

```python
result = await async_client.profiling_groups.with_raw_response.batch_get_frame_metric_data("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchGetFrameMetricDataResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetFrameMetricDataErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>profiling_group_name</code> | <code>str</code> | The name of the profiling group associated with the the frame metrics used to return the time series values. |
| <code>start_time</code> | <code>RFC3339DateTime \| None</code> | The start time of the time period for the frame metrics used to return the time series values. This is specified using the ISO 8601 format. For example, 2020-06-01T13:15:02.001Z represents 1 millisecond past June 1, 2020 1:15:02 PM UTC.<br>**Default**: <code>None</code> |
| <code>end_time</code> | <code>RFC3339DateTime \| None</code> | The end time of the time period for the returned time series values. This is specified using the ISO 8601 format. For example, 2020-06-01T13:15:02.001Z represents 1 millisecond past June 1, 2020 1:15:02 PM UTC.<br>**Default**: <code>None</code> |
| <code>period</code> | <code>str \| None</code> | The duration of the frame metrics used to return the time series values. Specify using the ISO 8601 format. The maximum period duration is one day (PT24H or P1D).<br>**Default**: <code>None</code> |
| <code>target_resolution</code> | <code>str \| None</code> | The requested resolution of time steps for the returned time series of values. If the requested target resolution is not available due to data not being retained we provide a best effort result by falling back to the most granular available resolution after the target resolution. There are 3 valid values. P1D — 1 day PT1H — 1 hour PT5M — 5 minutes<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[ProfilingGroupsFramesMetricsRequest](amazon_codeguru_profiler/models/profiling_groups_frames_metrics_request.py) \| [ProfilingGroupsFramesMetricsRequestDict](amazon_codeguru_profiler/models/profiling_groups_frames_metrics_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeguru_profiler/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeguru_profiler/core/results.py)&#91;[BatchGetFrameMetricDataResponse](amazon_codeguru_profiler/models/batch_get_frame_metric_data_response.py), [BatchGetFrameMetricDataErrorBody](amazon_codeguru_profiler/errors/batch_get_frame_metric_data_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[BatchGetFrameMetricDataResponse](amazon_codeguru_profiler/models/batch_get_frame_metric_data_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[BatchGetFrameMetricDataErrorBody](amazon_codeguru_profiler/errors/batch_get_frame_metric_data_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeguru_profiler/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeguru_profiler/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeguru_profiler/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeguru_profiler/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeguru_profiler/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def configure_agent(profiling_group_name: str, *, body: ProfilingGroupsConfigureAgentRequest | ProfilingGroupsConfigureAgentRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ConfigureAgentResponse, ConfigureAgentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Used by profiler agents to report their current state and to receive remote configuration updates. For example, ConfigureAgent can be used to tell an agent whether to profile or not and for how long to return profiling data.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.profiling_groups.with_raw_response.configure_agent("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ConfigureAgentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ConfigureAgentErrorBody
```

**Async**

```python
result = await async_client.profiling_groups.with_raw_response.configure_agent("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ConfigureAgentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ConfigureAgentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>profiling_group_name</code> | <code>str</code> | The name of the profiling group for which the configured agent is collecting profiling data. |
| <code>body</code> | <code>[ProfilingGroupsConfigureAgentRequest](amazon_codeguru_profiler/models/profiling_groups_configure_agent_request.py) \| [ProfilingGroupsConfigureAgentRequestDict](amazon_codeguru_profiler/models/profiling_groups_configure_agent_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeguru_profiler/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeguru_profiler/core/results.py)&#91;[ConfigureAgentResponse](amazon_codeguru_profiler/models/configure_agent_response.py), [ConfigureAgentErrorBody](amazon_codeguru_profiler/errors/configure_agent_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ConfigureAgentResponse](amazon_codeguru_profiler/models/configure_agent_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ConfigureAgentErrorBody](amazon_codeguru_profiler/errors/configure_agent_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeguru_profiler/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeguru_profiler/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeguru_profiler/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeguru_profiler/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeguru_profiler/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_profiling_group(client_token: str, *, body: ProfilingGroupsRequest | ProfilingGroupsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateProfilingGroupResponse, CreateProfilingGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a profiling group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.profiling_groups.with_raw_response.create_profiling_group("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateProfilingGroupResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateProfilingGroupErrorBody
```

**Async**

```python
result = await async_client.profiling_groups.with_raw_response.create_profiling_group("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateProfilingGroupResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateProfilingGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>client_token</code> | <code>str</code> | Amazon CodeGuru Profiler uses this universally unique identifier (UUID) to prevent the accidental creation of duplicate profiling groups if there are failures and retries. |
| <code>body</code> | <code>[ProfilingGroupsRequest](amazon_codeguru_profiler/models/profiling_groups_request.py) \| [ProfilingGroupsRequestDict](amazon_codeguru_profiler/models/profiling_groups_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeguru_profiler/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeguru_profiler/core/results.py)&#91;[CreateProfilingGroupResponse](amazon_codeguru_profiler/models/create_profiling_group_response.py), [CreateProfilingGroupErrorBody](amazon_codeguru_profiler/errors/create_profiling_group_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateProfilingGroupResponse](amazon_codeguru_profiler/models/create_profiling_group_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateProfilingGroupErrorBody](amazon_codeguru_profiler/errors/create_profiling_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeguru_profiler/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codeguru_profiler/models/service_quota_exceeded_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codeguru_profiler/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeguru_profiler/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeguru_profiler/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeguru_profiler/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_profiling_group(profiling_group_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteProfilingGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a profiling group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.profiling_groups.with_raw_response.delete_profiling_group("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteProfilingGroupErrorBody
```

**Async**

```python
result = await async_client.profiling_groups.with_raw_response.delete_profiling_group("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteProfilingGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>profiling_group_name</code> | <code>str</code> | The name of the profiling group to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeguru_profiler/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeguru_profiler/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteProfilingGroupErrorBody](amazon_codeguru_profiler/errors/delete_profiling_group_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteProfilingGroupErrorBody](amazon_codeguru_profiler/errors/delete_profiling_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeguru_profiler/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeguru_profiler/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codeguru_profiler/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeguru_profiler/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeguru_profiler/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeguru_profiler/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_profiling_group(profiling_group_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeProfilingGroupResponse, DescribeProfilingGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a ProfilingGroupDescription object that contains information about the requested profiling group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.profiling_groups.with_raw_response.describe_profiling_group("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeProfilingGroupResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeProfilingGroupErrorBody
```

**Async**

```python
result = await async_client.profiling_groups.with_raw_response.describe_profiling_group("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeProfilingGroupResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeProfilingGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>profiling_group_name</code> | <code>str</code> | The name of the profiling group to get information about. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeguru_profiler/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeguru_profiler/core/results.py)&#91;[DescribeProfilingGroupResponse](amazon_codeguru_profiler/models/describe_profiling_group_response.py), [DescribeProfilingGroupErrorBody](amazon_codeguru_profiler/errors/describe_profiling_group_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeProfilingGroupResponse](amazon_codeguru_profiler/models/describe_profiling_group_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeProfilingGroupErrorBody](amazon_codeguru_profiler/errors/describe_profiling_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeguru_profiler/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeguru_profiler/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeguru_profiler/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeguru_profiler/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeguru_profiler/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_notification_configuration(profiling_group_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetNotificationConfigurationResponse, GetNotificationConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get the current configuration for anomaly notifications for a profiling group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.profiling_groups.with_raw_response.get_notification_configuration("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetNotificationConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetNotificationConfigurationErrorBody
```

**Async**

```python
result = await async_client.profiling_groups.with_raw_response.get_notification_configuration("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetNotificationConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetNotificationConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>profiling_group_name</code> | <code>str</code> | The name of the profiling group we want to get the notification configuration for. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeguru_profiler/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeguru_profiler/core/results.py)&#91;[GetNotificationConfigurationResponse](amazon_codeguru_profiler/models/get_notification_configuration_response.py), [GetNotificationConfigurationErrorBody](amazon_codeguru_profiler/errors/get_notification_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetNotificationConfigurationResponse](amazon_codeguru_profiler/models/get_notification_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetNotificationConfigurationErrorBody](amazon_codeguru_profiler/errors/get_notification_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeguru_profiler/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeguru_profiler/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeguru_profiler/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeguru_profiler/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeguru_profiler/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_policy(profiling_group_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetPolicyResponse, GetPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the JSON-formatted resource-based policy on a profiling group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.profiling_groups.with_raw_response.get_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetPolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPolicyErrorBody
```

**Async**

```python
result = await async_client.profiling_groups.with_raw_response.get_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetPolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>profiling_group_name</code> | <code>str</code> | The name of the profiling group. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeguru_profiler/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeguru_profiler/core/results.py)&#91;[GetPolicyResponse](amazon_codeguru_profiler/models/get_policy_response.py), [GetPolicyErrorBody](amazon_codeguru_profiler/errors/get_policy_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetPolicyResponse](amazon_codeguru_profiler/models/get_policy_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetPolicyErrorBody](amazon_codeguru_profiler/errors/get_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ResourceNotFoundException](amazon_codeguru_profiler/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeguru_profiler/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeguru_profiler/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeguru_profiler/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_profile(profiling_group_name: str, *, start_time: RFC3339DateTime | None = None, period: str | None = None, end_time: RFC3339DateTime | None = None, max_depth: int | None = None, accept: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetProfileResponse, GetProfileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the aggregated profile of a profiling group for a specified time range. Amazon CodeGuru Profiler collects posted agent profiles for a profiling group into aggregated profiles. Because aggregated profiles expire over time GetProfile is not idempotent. Specify the time range for the requested aggregated profile using 1 or 2 of the following parameters: startTime, endTime, period. The maximum time range allowed is 7 days. If you specify all 3 parameters, an exception is thrown. If you specify only period, the latest aggregated profile is returned. Aggregated profiles are available with aggregation periods of 5 minutes, 1 hour, and 1 day, aligned to UTC. The aggregation period of an aggregated profile determines how long it is retained. For more information, see AggregatedProfileTime . The aggregated profile's aggregation period determines how long it is retained by CodeGuru Profiler. If the aggregation period is 5 minutes, the aggregated profile is retained for 15 days. If the aggregation period is 1 hour, the aggregated profile is retained for 60 days. If the aggregation period is 1 day, the aggregated profile is retained for 3 years. There are two use cases for calling GetProfi

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.profiling_groups.with_raw_response.get_profile("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetProfileResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetProfileErrorBody
```

**Async**

```python
result = await async_client.profiling_groups.with_raw_response.get_profile("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetProfileResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>profiling_group_name</code> | <code>str</code> | The name of the profiling group to get. |
| <code>start_time</code> | <code>RFC3339DateTime \| None</code> | The start time of the profile to get. Specify using the ISO 8601 format. For example, 2020-06-01T13:15:02.001Z represents 1 millisecond past June 1, 2020 1:15:02 PM UTC. If you specify startTime, then you must also specify period or endTime, but not both.<br>**Default**: <code>None</code> |
| <code>period</code> | <code>str \| None</code> | Used with startTime or endTime to specify the time range for the returned aggregated profile. Specify using the ISO 8601 format. For example, P1DT1H1M1S. To get the latest aggregated profile, specify only period.<br>**Default**: <code>None</code> |
| <code>end_time</code> | <code>RFC3339DateTime \| None</code> | The end time of the requested profile. Specify using the ISO 8601 format. For example, 2020-06-01T13:15:02.001Z represents 1 millisecond past June 1, 2020 1:15:02 PM UTC. If you specify endTime, then you must also specify period or startTime, but not both.<br>**Default**: <code>None</code> |
| <code>max_depth</code> | <code>int \| None</code> | The maximum depth of the stacks in the code that is represented in the aggregated profile. For example, if CodeGuru Profiler finds a method A, which calls method B, which calls method C, which calls method D, then the depth is 4. If the maxDepth is set to 2, then the aggregated profile contains representations of methods A and B.<br>**Default**: <code>None</code> |
| <code>accept</code> | <code>str \| None</code> | The format of the returned profiling data. The format maps to the Accept and Content-Type headers of the HTTP request. You can specify one of the following: or the default . application/json — standard JSON format application/x-amzn-ion — the Amazon Ion data format. For more information, see Amazon Ion.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeguru_profiler/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeguru_profiler/core/results.py)&#91;[GetProfileResponse](amazon_codeguru_profiler/models/get_profile_response.py), [GetProfileErrorBody](amazon_codeguru_profiler/errors/get_profile_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetProfileResponse](amazon_codeguru_profiler/models/get_profile_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetProfileErrorBody](amazon_codeguru_profiler/errors/get_profile_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeguru_profiler/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeguru_profiler/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeguru_profiler/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeguru_profiler/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeguru_profiler/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_profile_times(profiling_group_name: str, start_time: RFC3339DateTime, end_time: RFC3339DateTime, period: str, *, order_by: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListProfileTimesResponse, ListProfileTimesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the start times of the available aggregated profiles of a profiling group for an aggregation period within the specified time range.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.profiling_groups.with_raw_response.list_profile_times(
    "some example string",
    datetime(2024, 1, 15, 9, 30, 0, tzinfo=timezone.utc),
    datetime(2024, 1, 15, 9, 30, 0, tzinfo=timezone.utc),
    "some example string",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListProfileTimesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListProfileTimesErrorBody
```

**Async**

```python
result = await async_client.profiling_groups.with_raw_response.list_profile_times(
    "some example string",
    datetime(2024, 1, 15, 9, 30, 0, tzinfo=timezone.utc),
    datetime(2024, 1, 15, 9, 30, 0, tzinfo=timezone.utc),
    "some example string",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListProfileTimesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListProfileTimesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>profiling_group_name</code> | <code>str</code> | The name of the profiling group. |
| <code>start_time</code> | <code>RFC3339DateTime</code> | The start time of the time range from which to list the profiles. |
| <code>end_time</code> | <code>RFC3339DateTime</code> | The end time of the time range from which to list the profiles. |
| <code>period</code> | <code>str</code> | The aggregation period. This specifies the period during which an aggregation profile collects posted agent profiles for a profiling group. There are 3 valid values. P1D — 1 day PT1H — 1 hour PT5M — 5 minutes |
| <code>order_by</code> | <code>str \| None</code> | The order (ascending or descending by start time of the profile) to use when listing profiles. Defaults to TIMESTAMP_DESCENDING.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of profile time results returned by ListProfileTimes in paginated output. When this parameter is used, ListProfileTimes only returns maxResults results in a single page with a nextToken response element. The remaining results of the initial request can be seen by sending another ListProfileTimes request with the returned nextToken value.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The nextToken value returned from a previous paginated ListProfileTimes request where maxResults was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the nextToken value. This token should be treated as an opaque identifier that is only used to retrieve the next items in a list and not for other programmatic purposes.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeguru_profiler/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeguru_profiler/core/results.py)&#91;[ListProfileTimesResponse](amazon_codeguru_profiler/models/list_profile_times_response.py), [ListProfileTimesErrorBody](amazon_codeguru_profiler/errors/list_profile_times_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListProfileTimesResponse](amazon_codeguru_profiler/models/list_profile_times_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListProfileTimesErrorBody](amazon_codeguru_profiler/errors/list_profile_times_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeguru_profiler/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeguru_profiler/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeguru_profiler/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeguru_profiler/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeguru_profiler/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_profiling_groups(*, next_token: str | None = None, max_results: int | None = None, include_description: bool | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListProfilingGroupsResponse, ListProfilingGroupsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of profiling groups. The profiling groups are returned as ProfilingGroupDescription objects.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.profiling_groups.with_raw_response.list_profiling_groups()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListProfilingGroupsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListProfilingGroupsErrorBody
```

**Async**

```python
result = await async_client.profiling_groups.with_raw_response.list_profiling_groups()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListProfilingGroupsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListProfilingGroupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>next_token</code> | <code>str \| None</code> | The nextToken value returned from a previous paginated ListProfilingGroups request where maxResults was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the nextToken value. This token should be treated as an opaque identifier that is only used to retrieve the next items in a list and not for other programmatic purposes.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of profiling groups results returned by ListProfilingGroups in paginated output. When this parameter is used, ListProfilingGroups only returns maxResults results in a single page along with a nextToken response element. The remaining results of the initial request can be seen by sending another ListProfilingGroups request with the returned nextToken value.<br>**Default**: <code>None</code> |
| <code>include_description</code> | <code>bool \| None</code> | A Boolean value indicating whether to include a description. If true, then a list of ProfilingGroupDescription objects that contain detailed information about profiling groups is returned. If false, then a list of profiling group names is returned.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeguru_profiler/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeguru_profiler/core/results.py)&#91;[ListProfilingGroupsResponse](amazon_codeguru_profiler/models/list_profiling_groups_response.py), [ListProfilingGroupsErrorBody](amazon_codeguru_profiler/errors/list_profiling_groups_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListProfilingGroupsResponse](amazon_codeguru_profiler/models/list_profiling_groups_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListProfilingGroupsErrorBody](amazon_codeguru_profiler/errors/list_profiling_groups_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 429 | <code>[ThrottlingException](amazon_codeguru_profiler/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeguru_profiler/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeguru_profiler/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_agent_profile(profiling_group_name: str, *, profile_token: str | None = None, body: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], PostAgentProfileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Submits profiling data to an aggregated profile of a profiling group. To get an aggregated profile that is created with this profiling data, use GetProfile .

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.profiling_groups.with_raw_response.post_agent_profile("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostAgentProfileErrorBody
```

**Async**

```python
result = await async_client.profiling_groups.with_raw_response.post_agent_profile("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostAgentProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>profiling_group_name</code> | <code>str</code> | The name of the profiling group with the aggregated profile that receives the submitted profiling data. |
| <code>profile_token</code> | <code>str \| None</code> | Amazon CodeGuru Profiler uses this universally unique identifier (UUID) to prevent the accidental submission of duplicate profiling data if there are failures and retries.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>str \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeguru_profiler/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeguru_profiler/core/results.py)&#91;dict&#91;str, Any&#93;, [PostAgentProfileErrorBody](amazon_codeguru_profiler/errors/post_agent_profile_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[PostAgentProfileErrorBody](amazon_codeguru_profiler/errors/post_agent_profile_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeguru_profiler/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeguru_profiler/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeguru_profiler/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeguru_profiler/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeguru_profiler/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_permission(profiling_group_name: str, action_group: str, *, body: ProfilingGroupsPolicyRequest | ProfilingGroupsPolicyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PutPermissionResponse, PutPermissionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds permissions to a profiling group's resource-based policy that are provided using an action group. If a profiling group doesn't have a resource-based policy, one is created for it using the permissions in the action group and the roles and users in the principals parameter. The one supported action group that can be added is agentPermission which grants ConfigureAgent and PostAgent permissions. For more information, see Resource-based policies in CodeGuru Profiler in the Amazon CodeGuru Profiler User Guide, ConfigureAgent , and PostAgentProfile . The first time you call PutPermission on a profiling group, do not specify a revisionId because it doesn't have a resource-based policy. Subsequent calls must provide a revisionId to specify which revision of the resource-based policy to add the permissions to. The response contains the profiling group's JSON-formatted resource policy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.profiling_groups.with_raw_response.put_permission("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PutPermissionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutPermissionErrorBody
```

**Async**

```python
result = await async_client.profiling_groups.with_raw_response.put_permission(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PutPermissionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutPermissionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>profiling_group_name</code> | <code>str</code> | The name of the profiling group to grant access to. |
| <code>action_group</code> | <code>str</code> | Specifies an action group that contains permissions to add to a profiling group resource. One action group is supported, agentPermissions, which grants permission to perform actions required by the profiling agent, ConfigureAgent and PostAgentProfile permissions. |
| <code>body</code> | <code>[ProfilingGroupsPolicyRequest](amazon_codeguru_profiler/models/profiling_groups_policy_request.py) \| [ProfilingGroupsPolicyRequestDict](amazon_codeguru_profiler/models/profiling_groups_policy_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeguru_profiler/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeguru_profiler/core/results.py)&#91;[PutPermissionResponse](amazon_codeguru_profiler/models/put_permission_response.py), [PutPermissionErrorBody](amazon_codeguru_profiler/errors/put_permission_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PutPermissionResponse](amazon_codeguru_profiler/models/put_permission_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[PutPermissionErrorBody](amazon_codeguru_profiler/errors/put_permission_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeguru_profiler/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeguru_profiler/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codeguru_profiler/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeguru_profiler/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeguru_profiler/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeguru_profiler/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def remove_notification_channel(profiling_group_name: str, channel_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RemoveNotificationChannelResponse, RemoveNotificationChannelErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Remove one anomaly notifications channel for a profiling group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.profiling_groups.with_raw_response.remove_notification_channel(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RemoveNotificationChannelResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveNotificationChannelErrorBody
```

**Async**

```python
result = await async_client.profiling_groups.with_raw_response.remove_notification_channel(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RemoveNotificationChannelResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveNotificationChannelErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>profiling_group_name</code> | <code>str</code> | The name of the profiling group we want to change notification configuration for. |
| <code>channel_id</code> | <code>str</code> | The id of the channel that we want to stop receiving notifications. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeguru_profiler/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeguru_profiler/core/results.py)&#91;[RemoveNotificationChannelResponse](amazon_codeguru_profiler/models/remove_notification_channel_response.py), [RemoveNotificationChannelErrorBody](amazon_codeguru_profiler/errors/remove_notification_channel_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RemoveNotificationChannelResponse](amazon_codeguru_profiler/models/remove_notification_channel_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[RemoveNotificationChannelErrorBody](amazon_codeguru_profiler/errors/remove_notification_channel_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeguru_profiler/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeguru_profiler/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeguru_profiler/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeguru_profiler/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeguru_profiler/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def remove_permission(profiling_group_name: str, action_group: str, revision_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RemovePermissionResponse, RemovePermissionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes permissions from a profiling group's resource-based policy that are provided using an action group. The one supported action group that can be removed is agentPermission which grants ConfigureAgent and PostAgent permissions. For more information, see Resource-based policies in CodeGuru Profiler in the Amazon CodeGuru Profiler User Guide, ConfigureAgent , and PostAgentProfile .

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.profiling_groups.with_raw_response.remove_permission(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RemovePermissionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemovePermissionErrorBody
```

**Async**

```python
result = await async_client.profiling_groups.with_raw_response.remove_permission(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RemovePermissionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemovePermissionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>profiling_group_name</code> | <code>str</code> | The name of the profiling group. |
| <code>action_group</code> | <code>str</code> | Specifies an action group that contains the permissions to remove from a profiling group's resource-based policy. One action group is supported, agentPermissions, which grants ConfigureAgent and PostAgentProfile permissions. |
| <code>revision_id</code> | <code>str</code> | A universally unique identifier (UUID) for the revision of the resource-based policy from which you want to remove permissions. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeguru_profiler/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeguru_profiler/core/results.py)&#91;[RemovePermissionResponse](amazon_codeguru_profiler/models/remove_permission_response.py), [RemovePermissionErrorBody](amazon_codeguru_profiler/errors/remove_permission_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RemovePermissionResponse](amazon_codeguru_profiler/models/remove_permission_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[RemovePermissionErrorBody](amazon_codeguru_profiler/errors/remove_permission_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeguru_profiler/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeguru_profiler/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codeguru_profiler/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeguru_profiler/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeguru_profiler/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeguru_profiler/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_profiling_group(profiling_group_name: str, *, body: ProfilingGroupsRequestUpdateProfilingGroup | ProfilingGroupsRequestUpdateProfilingGroupDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateProfilingGroupResponse, UpdateProfilingGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a profiling group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.profiling_groups.with_raw_response.update_profiling_group("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateProfilingGroupResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateProfilingGroupErrorBody
```

**Async**

```python
result = await async_client.profiling_groups.with_raw_response.update_profiling_group("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateProfilingGroupResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateProfilingGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>profiling_group_name</code> | <code>str</code> | The name of the profiling group to update. |
| <code>body</code> | <code>[ProfilingGroupsRequestUpdateProfilingGroup](amazon_codeguru_profiler/models/profiling_groups_request_update_profiling_group.py) \| [ProfilingGroupsRequestUpdateProfilingGroupDict](amazon_codeguru_profiler/models/profiling_groups_request_update_profiling_group.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeguru_profiler/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeguru_profiler/core/results.py)&#91;[UpdateProfilingGroupResponse](amazon_codeguru_profiler/models/update_profiling_group_response.py), [UpdateProfilingGroupErrorBody](amazon_codeguru_profiler/errors/update_profiling_group_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateProfilingGroupResponse](amazon_codeguru_profiler/models/update_profiling_group_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateProfilingGroupErrorBody](amazon_codeguru_profiler/errors/update_profiling_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeguru_profiler/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeguru_profiler/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codeguru_profiler/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codeguru_profiler/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeguru_profiler/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeguru_profiler/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Tags

> Source: [Tags](amazon_codeguru_profiler/apis/tags.py)

<details>
<summary><code>def list_tags_for_resource(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListTagsForResourceResponse, ListTagsForResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of the tags that are assigned to a specified resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.list_tags_for_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.list_tags_for_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the resource that contains the tags to return. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeguru_profiler/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeguru_profiler/core/results.py)&#91;[ListTagsForResourceResponse](amazon_codeguru_profiler/models/list_tags_for_resource_response.py), [ListTagsForResourceErrorBody](amazon_codeguru_profiler/errors/list_tags_for_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListTagsForResourceResponse](amazon_codeguru_profiler/models/list_tags_for_resource_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListTagsForResourceErrorBody](amazon_codeguru_profiler/errors/list_tags_for_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeguru_profiler/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeguru_profiler/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeguru_profiler/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeguru_profiler/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], TagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Use to assign one or more tags to a resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.tag_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.tag_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the resource that the tags are added to. |
| <code>body</code> | <code>[TagsRequest](amazon_codeguru_profiler/models/tags_request.py) \| [TagsRequestDict](amazon_codeguru_profiler/models/tags_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeguru_profiler/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeguru_profiler/core/results.py)&#91;dict&#91;str, Any&#93;, [TagResourceErrorBody](amazon_codeguru_profiler/errors/tag_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[TagResourceErrorBody](amazon_codeguru_profiler/errors/tag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeguru_profiler/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeguru_profiler/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeguru_profiler/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeguru_profiler/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UntagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Use to remove one or more tags from a resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.untag_resource("some example string", ["some example string"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.untag_resource("some example string", ["some example string"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the resource that contains the tags to remove. |
| <code>tag_keys</code> | <code>list&#91;str&#93;</code> | A list of tag keys. Existing tags of resources with keys in this list are removed from the specified resource. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codeguru_profiler/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codeguru_profiler/core/results.py)&#91;dict&#91;str, Any&#93;, [UntagResourceErrorBody](amazon_codeguru_profiler/errors/untag_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UntagResourceErrorBody](amazon_codeguru_profiler/errors/untag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codeguru_profiler/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codeguru_profiler/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_codeguru_profiler/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codeguru_profiler/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

