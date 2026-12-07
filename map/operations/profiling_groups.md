<!-- Generated file — do not edit; regenerated with the SDK. -->

# ProfilingGroups — operations

Accessor: `client.profiling_groups` · Source: `amazon_codeguru_profiler/apis/profiling_groups.py` · 16 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.profiling_groups.add_notification_channels

- **Route**: `POST /profilingGroups/{profilingGroupName}/notificationConfiguration`
- **Auth**: `sigv4`
- **Signature**: `def add_notification_channels(profiling_group_name: str, *, body: ProfilingGroupsNotificationConfigurationRequest | ProfilingGroupsNotificationConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `profiling_group_name`
- **Params**: `profiling_group_name` — path `profilingGroupName` · `body` — JSON body
- **Returns (parsed)**: `AddNotificationChannelsResponse`
- **Returns (raw)**: `ApiResult[AddNotificationChannelsResponse, AddNotificationChannelsErrorBody]`
- **Error**: `AddNotificationChannelsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ProfilingGroupsNotificationConfigurationRequest` | `amazon_codeguru_profiler/models/profiling_groups_notification_configuration_request.py` |
| `ProfilingGroupsNotificationConfigurationRequestDict` | `amazon_codeguru_profiler/models/profiling_groups_notification_configuration_request.py` |
| `AddNotificationChannelsResponse` | `amazon_codeguru_profiler/models/add_notification_channels_response.py` |
| `AddNotificationChannelsErrorBody` | `amazon_codeguru_profiler/errors/add_notification_channels_error.py` |
| `ValidationException` | `amazon_codeguru_profiler/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codeguru_profiler/models/service_quota_exceeded_exception.py` |
| `ResourceNotFoundException` | `amazon_codeguru_profiler/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codeguru_profiler/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codeguru_profiler/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeguru_profiler/models/internal_server_exception.py` |

### client.profiling_groups.batch_get_frame_metric_data

- **Route**: `POST /profilingGroups/{profilingGroupName}/frames/-/metrics`
- **Auth**: `sigv4`
- **Signature**: `def batch_get_frame_metric_data(profiling_group_name: str, *, start_time: RFC3339DateTime | None = None, end_time: RFC3339DateTime | None = None, period: str | None = None, target_resolution: str | None = None, body: ProfilingGroupsFramesMetricsRequest | ProfilingGroupsFramesMetricsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `profiling_group_name`
- **Params**: `profiling_group_name` — path `profilingGroupName` · `start_time` — query `startTime` · `end_time` — query `endTime` · `period` — query · `target_resolution` — query `targetResolution` · `body` — JSON body
- **Returns (parsed)**: `BatchGetFrameMetricDataResponse`
- **Returns (raw)**: `ApiResult[BatchGetFrameMetricDataResponse, BatchGetFrameMetricDataErrorBody]`
- **Error**: `BatchGetFrameMetricDataErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ProfilingGroupsFramesMetricsRequest` | `amazon_codeguru_profiler/models/profiling_groups_frames_metrics_request.py` |
| `ProfilingGroupsFramesMetricsRequestDict` | `amazon_codeguru_profiler/models/profiling_groups_frames_metrics_request.py` |
| `BatchGetFrameMetricDataResponse` | `amazon_codeguru_profiler/models/batch_get_frame_metric_data_response.py` |
| `BatchGetFrameMetricDataErrorBody` | `amazon_codeguru_profiler/errors/batch_get_frame_metric_data_error.py` |
| `ValidationException` | `amazon_codeguru_profiler/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_codeguru_profiler/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_codeguru_profiler/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeguru_profiler/models/internal_server_exception.py` |

### client.profiling_groups.configure_agent

- **Route**: `POST /profilingGroups/{profilingGroupName}/configureAgent`
- **Auth**: `sigv4`
- **Signature**: `def configure_agent(profiling_group_name: str, *, body: ProfilingGroupsConfigureAgentRequest | ProfilingGroupsConfigureAgentRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `profiling_group_name`
- **Params**: `profiling_group_name` — path `profilingGroupName` · `body` — JSON body
- **Returns (parsed)**: `ConfigureAgentResponse`
- **Returns (raw)**: `ApiResult[ConfigureAgentResponse, ConfigureAgentErrorBody]`
- **Error**: `ConfigureAgentErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ProfilingGroupsConfigureAgentRequest` | `amazon_codeguru_profiler/models/profiling_groups_configure_agent_request.py` |
| `ProfilingGroupsConfigureAgentRequestDict` | `amazon_codeguru_profiler/models/profiling_groups_configure_agent_request.py` |
| `ConfigureAgentResponse` | `amazon_codeguru_profiler/models/configure_agent_response.py` |
| `ConfigureAgentErrorBody` | `amazon_codeguru_profiler/errors/configure_agent_error.py` |
| `ValidationException` | `amazon_codeguru_profiler/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_codeguru_profiler/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_codeguru_profiler/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeguru_profiler/models/internal_server_exception.py` |

### client.profiling_groups.create_profiling_group

- **Route**: `POST /profilingGroups`
- **Auth**: `sigv4`
- **Signature**: `def create_profiling_group(client_token: str, *, body: ProfilingGroupsRequest | ProfilingGroupsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `client_token`
- **Params**: `client_token` — query `clientToken` · `body` — JSON body
- **Returns (parsed)**: `CreateProfilingGroupResponse`
- **Returns (raw)**: `ApiResult[CreateProfilingGroupResponse, CreateProfilingGroupErrorBody]`
- **Error**: `CreateProfilingGroupErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ProfilingGroupsRequest` | `amazon_codeguru_profiler/models/profiling_groups_request.py` |
| `ProfilingGroupsRequestDict` | `amazon_codeguru_profiler/models/profiling_groups_request.py` |
| `CreateProfilingGroupResponse` | `amazon_codeguru_profiler/models/create_profiling_group_response.py` |
| `CreateProfilingGroupErrorBody` | `amazon_codeguru_profiler/errors/create_profiling_group_error.py` |
| `ValidationException` | `amazon_codeguru_profiler/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codeguru_profiler/models/service_quota_exceeded_exception.py` |
| `ConflictException` | `amazon_codeguru_profiler/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codeguru_profiler/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeguru_profiler/models/internal_server_exception.py` |

### client.profiling_groups.delete_profiling_group

- **Route**: `DELETE /profilingGroups/{profilingGroupName}`
- **Auth**: `sigv4`
- **Signature**: `def delete_profiling_group(profiling_group_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `profiling_group_name`
- **Params**: `profiling_group_name` — path `profilingGroupName`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteProfilingGroupErrorBody]`
- **Error**: `DeleteProfilingGroupErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteProfilingGroupErrorBody` | `amazon_codeguru_profiler/errors/delete_profiling_group_error.py` |
| `ValidationException` | `amazon_codeguru_profiler/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_codeguru_profiler/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codeguru_profiler/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codeguru_profiler/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeguru_profiler/models/internal_server_exception.py` |

### client.profiling_groups.describe_profiling_group

- **Route**: `GET /profilingGroups/{profilingGroupName}`
- **Auth**: `sigv4`
- **Signature**: `def describe_profiling_group(profiling_group_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `profiling_group_name`
- **Params**: `profiling_group_name` — path `profilingGroupName`
- **Returns (parsed)**: `DescribeProfilingGroupResponse`
- **Returns (raw)**: `ApiResult[DescribeProfilingGroupResponse, DescribeProfilingGroupErrorBody]`
- **Error**: `DescribeProfilingGroupErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeProfilingGroupResponse` | `amazon_codeguru_profiler/models/describe_profiling_group_response.py` |
| `DescribeProfilingGroupErrorBody` | `amazon_codeguru_profiler/errors/describe_profiling_group_error.py` |
| `ValidationException` | `amazon_codeguru_profiler/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_codeguru_profiler/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_codeguru_profiler/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeguru_profiler/models/internal_server_exception.py` |

### client.profiling_groups.get_notification_configuration

- **Route**: `GET /profilingGroups/{profilingGroupName}/notificationConfiguration`
- **Auth**: `sigv4`
- **Signature**: `def get_notification_configuration(profiling_group_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `profiling_group_name`
- **Params**: `profiling_group_name` — path `profilingGroupName`
- **Returns (parsed)**: `GetNotificationConfigurationResponse`
- **Returns (raw)**: `ApiResult[GetNotificationConfigurationResponse, GetNotificationConfigurationErrorBody]`
- **Error**: `GetNotificationConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetNotificationConfigurationResponse` | `amazon_codeguru_profiler/models/get_notification_configuration_response.py` |
| `GetNotificationConfigurationErrorBody` | `amazon_codeguru_profiler/errors/get_notification_configuration_error.py` |
| `ValidationException` | `amazon_codeguru_profiler/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_codeguru_profiler/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_codeguru_profiler/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeguru_profiler/models/internal_server_exception.py` |

### client.profiling_groups.get_policy

- **Route**: `GET /profilingGroups/{profilingGroupName}/policy`
- **Auth**: `sigv4`
- **Signature**: `def get_policy(profiling_group_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `profiling_group_name`
- **Params**: `profiling_group_name` — path `profilingGroupName`
- **Returns (parsed)**: `GetPolicyResponse`
- **Returns (raw)**: `ApiResult[GetPolicyResponse, GetPolicyErrorBody]`
- **Error**: `GetPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetPolicyResponse` | `amazon_codeguru_profiler/models/get_policy_response.py` |
| `GetPolicyErrorBody` | `amazon_codeguru_profiler/errors/get_policy_error.py` |
| `ResourceNotFoundException` | `amazon_codeguru_profiler/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_codeguru_profiler/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeguru_profiler/models/internal_server_exception.py` |

### client.profiling_groups.get_profile

- **Route**: `GET /profilingGroups/{profilingGroupName}/profile`
- **Auth**: `sigv4`
- **Signature**: `def get_profile(profiling_group_name: str, *, start_time: RFC3339DateTime | None = None, period: str | None = None, end_time: RFC3339DateTime | None = None, max_depth: int | None = None, accept: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `profiling_group_name`
- **Params**: `profiling_group_name` — path `profilingGroupName` · `start_time` — query `startTime` · `period` — query · `end_time` — query `endTime` · `max_depth` — query `maxDepth` · `accept` — header `Accept`
- **Returns (parsed)**: `GetProfileResponse`
- **Returns (raw)**: `ApiResult[GetProfileResponse, GetProfileErrorBody]`
- **Error**: `GetProfileErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetProfileResponse` | `amazon_codeguru_profiler/models/get_profile_response.py` |
| `GetProfileErrorBody` | `amazon_codeguru_profiler/errors/get_profile_error.py` |
| `ValidationException` | `amazon_codeguru_profiler/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_codeguru_profiler/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_codeguru_profiler/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeguru_profiler/models/internal_server_exception.py` |

### client.profiling_groups.list_profile_times

- **Route**: `GET /profilingGroups/{profilingGroupName}/profileTimes`
- **Auth**: `sigv4`
- **Signature**: `def list_profile_times(profiling_group_name: str, start_time: RFC3339DateTime, end_time: RFC3339DateTime, period: str, *, order_by: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `profiling_group_name`, `start_time`, `end_time`, `period`
- **Params**: `profiling_group_name` — path `profilingGroupName` · `start_time` — query `startTime` · `end_time` — query `endTime` · `period` — query · `order_by` — query `orderBy` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListProfileTimesResponse`
- **Returns (raw)**: `ApiResult[ListProfileTimesResponse, ListProfileTimesErrorBody]`
- **Error**: `ListProfileTimesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListProfileTimesResponse` | `amazon_codeguru_profiler/models/list_profile_times_response.py` |
| `ListProfileTimesErrorBody` | `amazon_codeguru_profiler/errors/list_profile_times_error.py` |
| `ValidationException` | `amazon_codeguru_profiler/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_codeguru_profiler/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_codeguru_profiler/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeguru_profiler/models/internal_server_exception.py` |

### client.profiling_groups.list_profiling_groups

- **Route**: `GET /profilingGroups`
- **Auth**: `sigv4`
- **Signature**: `def list_profiling_groups(*, next_token: str | None = None, max_results: int | None = None, include_description: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults` · `include_description` — query `includeDescription`
- **Returns (parsed)**: `ListProfilingGroupsResponse`
- **Returns (raw)**: `ApiResult[ListProfilingGroupsResponse, ListProfilingGroupsErrorBody]`
- **Error**: `ListProfilingGroupsErrorBody` — **Case A (typed)**
- **Error arms**: `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListProfilingGroupsResponse` | `amazon_codeguru_profiler/models/list_profiling_groups_response.py` |
| `ListProfilingGroupsErrorBody` | `amazon_codeguru_profiler/errors/list_profiling_groups_error.py` |
| `ThrottlingException` | `amazon_codeguru_profiler/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeguru_profiler/models/internal_server_exception.py` |

### client.profiling_groups.post_agent_profile

- **Route**: `POST /profilingGroups/{profilingGroupName}/agentProfile`
- **Auth**: `sigv4`
- **Signature**: `def post_agent_profile(profiling_group_name: str, *, profile_token: str | None = None, body: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `profiling_group_name`
- **Params**: `profiling_group_name` — path `profilingGroupName` · `profile_token` — query `profileToken` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], PostAgentProfileErrorBody]`
- **Error**: `PostAgentProfileErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PostAgentProfileErrorBody` | `amazon_codeguru_profiler/errors/post_agent_profile_error.py` |
| `ValidationException` | `amazon_codeguru_profiler/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_codeguru_profiler/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_codeguru_profiler/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeguru_profiler/models/internal_server_exception.py` |

### client.profiling_groups.put_permission

- **Route**: `PUT /profilingGroups/{profilingGroupName}/policy/{actionGroup}`
- **Auth**: `sigv4`
- **Signature**: `def put_permission(profiling_group_name: str, action_group: str, *, body: ProfilingGroupsPolicyRequest | ProfilingGroupsPolicyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `profiling_group_name`, `action_group`
- **Params**: `profiling_group_name` — path `profilingGroupName` · `action_group` — path `actionGroup` · `body` — JSON body
- **Returns (parsed)**: `PutPermissionResponse`
- **Returns (raw)**: `ApiResult[PutPermissionResponse, PutPermissionErrorBody]`
- **Error**: `PutPermissionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ProfilingGroupsPolicyRequest` | `amazon_codeguru_profiler/models/profiling_groups_policy_request.py` |
| `ProfilingGroupsPolicyRequestDict` | `amazon_codeguru_profiler/models/profiling_groups_policy_request.py` |
| `PutPermissionResponse` | `amazon_codeguru_profiler/models/put_permission_response.py` |
| `PutPermissionErrorBody` | `amazon_codeguru_profiler/errors/put_permission_error.py` |
| `ValidationException` | `amazon_codeguru_profiler/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_codeguru_profiler/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codeguru_profiler/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codeguru_profiler/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeguru_profiler/models/internal_server_exception.py` |

### client.profiling_groups.remove_notification_channel

- **Route**: `DELETE /profilingGroups/{profilingGroupName}/notificationConfiguration/{channelId}`
- **Auth**: `sigv4`
- **Signature**: `def remove_notification_channel(profiling_group_name: str, channel_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `profiling_group_name`, `channel_id`
- **Params**: `profiling_group_name` — path `profilingGroupName` · `channel_id` — path `channelId`
- **Returns (parsed)**: `RemoveNotificationChannelResponse`
- **Returns (raw)**: `ApiResult[RemoveNotificationChannelResponse, RemoveNotificationChannelErrorBody]`
- **Error**: `RemoveNotificationChannelErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RemoveNotificationChannelResponse` | `amazon_codeguru_profiler/models/remove_notification_channel_response.py` |
| `RemoveNotificationChannelErrorBody` | `amazon_codeguru_profiler/errors/remove_notification_channel_error.py` |
| `ValidationException` | `amazon_codeguru_profiler/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_codeguru_profiler/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_codeguru_profiler/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeguru_profiler/models/internal_server_exception.py` |

### client.profiling_groups.remove_permission

- **Route**: `DELETE /profilingGroups/{profilingGroupName}/policy/{actionGroup}`
- **Auth**: `sigv4`
- **Signature**: `def remove_permission(profiling_group_name: str, action_group: str, revision_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `profiling_group_name`, `action_group`, `revision_id`
- **Params**: `profiling_group_name` — path `profilingGroupName` · `action_group` — path `actionGroup` · `revision_id` — query `revisionId`
- **Returns (parsed)**: `RemovePermissionResponse`
- **Returns (raw)**: `ApiResult[RemovePermissionResponse, RemovePermissionErrorBody]`
- **Error**: `RemovePermissionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RemovePermissionResponse` | `amazon_codeguru_profiler/models/remove_permission_response.py` |
| `RemovePermissionErrorBody` | `amazon_codeguru_profiler/errors/remove_permission_error.py` |
| `ValidationException` | `amazon_codeguru_profiler/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_codeguru_profiler/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codeguru_profiler/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codeguru_profiler/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeguru_profiler/models/internal_server_exception.py` |

### client.profiling_groups.update_profiling_group

- **Route**: `PUT /profilingGroups/{profilingGroupName}`
- **Auth**: `sigv4`
- **Signature**: `def update_profiling_group(profiling_group_name: str, *, body: ProfilingGroupsRequestUpdateProfilingGroup | ProfilingGroupsRequestUpdateProfilingGroupDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `profiling_group_name`
- **Params**: `profiling_group_name` — path `profilingGroupName` · `body` — JSON body
- **Returns (parsed)**: `UpdateProfilingGroupResponse`
- **Returns (raw)**: `ApiResult[UpdateProfilingGroupResponse, UpdateProfilingGroupErrorBody]`
- **Error**: `UpdateProfilingGroupErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ProfilingGroupsRequestUpdateProfilingGroup` | `amazon_codeguru_profiler/models/profiling_groups_request_update_profiling_group.py` |
| `ProfilingGroupsRequestUpdateProfilingGroupDict` | `amazon_codeguru_profiler/models/profiling_groups_request_update_profiling_group.py` |
| `UpdateProfilingGroupResponse` | `amazon_codeguru_profiler/models/update_profiling_group_response.py` |
| `UpdateProfilingGroupErrorBody` | `amazon_codeguru_profiler/errors/update_profiling_group_error.py` |
| `ValidationException` | `amazon_codeguru_profiler/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_codeguru_profiler/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codeguru_profiler/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codeguru_profiler/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeguru_profiler/models/internal_server_exception.py` |

