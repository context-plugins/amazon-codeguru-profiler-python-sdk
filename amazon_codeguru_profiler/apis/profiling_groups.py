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
from ..errors.add_notification_channels_error import (
    AddNotificationChannelsErrorBody,
    add_notification_channels_error_mapper,
)
from ..errors.batch_get_frame_metric_data_error import (
    BatchGetFrameMetricDataErrorBody,
    batch_get_frame_metric_data_error_mapper,
)
from ..errors.configure_agent_error import ConfigureAgentErrorBody, configure_agent_error_mapper
from ..errors.create_profiling_group_error import CreateProfilingGroupErrorBody, create_profiling_group_error_mapper
from ..errors.delete_profiling_group_error import DeleteProfilingGroupErrorBody, delete_profiling_group_error_mapper
from ..errors.describe_profiling_group_error import (
    DescribeProfilingGroupErrorBody,
    describe_profiling_group_error_mapper,
)
from ..errors.get_notification_configuration_error import (
    GetNotificationConfigurationErrorBody,
    get_notification_configuration_error_mapper,
)
from ..errors.get_policy_error import GetPolicyErrorBody, get_policy_error_mapper
from ..errors.get_profile_error import GetProfileErrorBody, get_profile_error_mapper
from ..errors.list_profile_times_error import ListProfileTimesErrorBody, list_profile_times_error_mapper
from ..errors.list_profiling_groups_error import ListProfilingGroupsErrorBody, list_profiling_groups_error_mapper
from ..errors.post_agent_profile_error import PostAgentProfileErrorBody, post_agent_profile_error_mapper
from ..errors.put_permission_error import PutPermissionErrorBody, put_permission_error_mapper
from ..errors.remove_notification_channel_error import (
    RemoveNotificationChannelErrorBody,
    remove_notification_channel_error_mapper,
)
from ..errors.remove_permission_error import RemovePermissionErrorBody, remove_permission_error_mapper
from ..errors.update_profiling_group_error import UpdateProfilingGroupErrorBody, update_profiling_group_error_mapper
from ..models.add_notification_channels_response import AddNotificationChannelsResponse
from ..models.batch_get_frame_metric_data_response import BatchGetFrameMetricDataResponse
from ..models.configure_agent_response import ConfigureAgentResponse
from ..models.create_profiling_group_response import CreateProfilingGroupResponse
from ..models.describe_profiling_group_response import DescribeProfilingGroupResponse
from ..models.get_notification_configuration_response import GetNotificationConfigurationResponse
from ..models.get_policy_response import GetPolicyResponse
from ..models.get_profile_response import GetProfileResponse
from ..models.list_profile_times_response import ListProfileTimesResponse
from ..models.list_profiling_groups_response import ListProfilingGroupsResponse
from ..models.profiling_groups_configure_agent_request import (
    ProfilingGroupsConfigureAgentRequest,
    ProfilingGroupsConfigureAgentRequestDict,
)
from ..models.profiling_groups_frames_metrics_request import (
    ProfilingGroupsFramesMetricsRequest,
    ProfilingGroupsFramesMetricsRequestDict,
)
from ..models.profiling_groups_notification_configuration_request import (
    ProfilingGroupsNotificationConfigurationRequest,
    ProfilingGroupsNotificationConfigurationRequestDict,
)
from ..models.profiling_groups_policy_request import ProfilingGroupsPolicyRequest, ProfilingGroupsPolicyRequestDict
from ..models.profiling_groups_request import ProfilingGroupsRequest, ProfilingGroupsRequestDict
from ..models.profiling_groups_request_update_profiling_group import (
    ProfilingGroupsRequestUpdateProfilingGroup,
    ProfilingGroupsRequestUpdateProfilingGroupDict,
)
from ..models.put_permission_response import PutPermissionResponse
from ..models.remove_notification_channel_response import RemoveNotificationChannelResponse
from ..models.remove_permission_response import RemovePermissionResponse
from ..models.update_profiling_group_response import UpdateProfilingGroupResponse
from ..server.server import Server


class ProfilingGroups:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ProfilingGroupsWithRawResponse(client, server, auth)

    def add_notification_channels(
        self,
        profiling_group_name: str,
        *,
        body: (
            ProfilingGroupsNotificationConfigurationRequest | ProfilingGroupsNotificationConfigurationRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AddNotificationChannelsResponse:
        """Add up to 2 anomaly notifications channels for a profiling group.

        Args:
            profiling_group_name: The name of the profiling group that we are setting up notifications for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | ResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.add_notification_channels(
                profiling_group_name, body=body, request_options=request_options
            ),
        )

    def batch_get_frame_metric_data(
        self,
        profiling_group_name: str,
        *,
        start_time: RFC3339DateTime | None = None,
        end_time: RFC3339DateTime | None = None,
        period: str | None = None,
        target_resolution: str | None = None,
        body: ProfilingGroupsFramesMetricsRequest | ProfilingGroupsFramesMetricsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchGetFrameMetricDataResponse:
        """Returns the time series of values for a requested list of frame metrics from a time period.

        Args:
            profiling_group_name: The name of the profiling group associated with the the frame metrics used to return
                the time series values.
            start_time: The start time of the time period for the frame metrics used to return the time series values.
                This is specified using the ISO 8601 format. For example, 2020-06-01T13:15:02.001Z represents 1
                millisecond past June 1, 2020 1:15:02 PM UTC.
            end_time: The end time of the time period for the returned time series values. This is specified using the
                ISO 8601 format. For example, 2020-06-01T13:15:02.001Z represents 1 millisecond past June 1, 2020
                1:15:02 PM UTC.
            period: The duration of the frame metrics used to return the time series values. Specify using the ISO 8601
                format. The maximum period duration is one day (PT24H or P1D).
            target_resolution: The requested resolution of time steps for the returned time series of values. If the
                requested target resolution is not available due to data not being retained we provide a best effort
                result by falling back to the most granular available resolution after the target resolution. There are
                3 valid values. P1D — 1 day PT1H — 1 hour PT5M — 5 minutes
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
            self._with_raw_response.batch_get_frame_metric_data(
                profiling_group_name,
                start_time=start_time,
                end_time=end_time,
                period=period,
                target_resolution=target_resolution,
                body=body,
                request_options=request_options,
            ),
        )

    def configure_agent(
        self,
        profiling_group_name: str,
        *,
        body: ProfilingGroupsConfigureAgentRequest | ProfilingGroupsConfigureAgentRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ConfigureAgentResponse:
        """Used by profiler agents to report their current state and to receive remote configuration updates. For
        example, ConfigureAgent can be used to tell an agent whether to profile or not and for how long to return
        profiling data.

        Args:
            profiling_group_name: The name of the profiling group for which the configured agent is collecting profiling
                data.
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
            self._with_raw_response.configure_agent(profiling_group_name, body=body, request_options=request_options)
        )

    def create_profiling_group(
        self,
        client_token: str,
        *,
        body: ProfilingGroupsRequest | ProfilingGroupsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateProfilingGroupResponse:
        """Creates a profiling group.

        Args:
            client_token: Amazon CodeGuru Profiler uses this universally unique identifier (UUID) to prevent the
                accidental creation of duplicate profiling groups if there are failures and retries.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ServiceQuotaExceededException ThrottlingException
                ValidationException ``error`` is ``ValidationException | ServiceQuotaExceededException |
                ConflictException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.create_profiling_group(client_token, body=body, request_options=request_options)
        )

    def delete_profiling_group(
        self, profiling_group_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a profiling group.

        Args:
            profiling_group_name: The name of the profiling group to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_profiling_group(profiling_group_name, request_options=request_options)
        )

    def describe_profiling_group(
        self, profiling_group_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeProfilingGroupResponse:
        """Returns a ProfilingGroupDescription object that contains information about the requested profiling group.

        Args:
            profiling_group_name: The name of the profiling group to get information about.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ValidationException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.describe_profiling_group(profiling_group_name, request_options=request_options)
        )

    def get_notification_configuration(
        self, profiling_group_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetNotificationConfigurationResponse:
        """Get the current configuration for anomaly notifications for a profiling group.

        Args:
            profiling_group_name: The name of the profiling group we want to get the notification configuration for.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ValidationException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_notification_configuration(
                profiling_group_name, request_options=request_options
            ),
        )

    def get_policy(
        self, profiling_group_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetPolicyResponse:
        """Returns the JSON-formatted resource-based policy on a profiling group.

        Args:
            profiling_group_name: The name of the profiling group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ``error`` is
                ``ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_policy(profiling_group_name, request_options=request_options))

    def get_profile(
        self,
        profiling_group_name: str,
        *,
        start_time: RFC3339DateTime | None = None,
        period: str | None = None,
        end_time: RFC3339DateTime | None = None,
        max_depth: int | None = None,
        accept: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetProfileResponse:
        """Gets the aggregated profile of a profiling group for a specified time range. Amazon CodeGuru Profiler
        collects posted agent profiles for a profiling group into aggregated profiles. Because aggregated profiles
        expire over time GetProfile is not idempotent. Specify the time range for the requested aggregated profile using
        1 or 2 of the following parameters: startTime, endTime, period. The maximum time range allowed is 7 days. If you
        specify all 3 parameters, an exception is thrown. If you specify only period, the latest aggregated profile is
        returned. Aggregated profiles are available with aggregation periods of 5 minutes, 1 hour, and 1 day, aligned to
        UTC. The aggregation period of an aggregated profile determines how long it is retained. For more information,
        see AggregatedProfileTime . The aggregated profile's aggregation period determines how long it is retained by
        CodeGuru Profiler. If the aggregation period is 5 minutes, the aggregated profile is retained for 15 days. If
        the aggregation period is 1 hour, the aggregated profile is retained for 60 days. If the aggregation period is 1
        day, the aggregated profile is retained for 3 years. There are two use cases for calling GetProfi

        Args:
            profiling_group_name: The name of the profiling group to get.
            start_time: The start time of the profile to get. Specify using the ISO 8601 format. For example,
                2020-06-01T13:15:02.001Z represents 1 millisecond past June 1, 2020 1:15:02 PM UTC. If you specify
                startTime, then you must also specify period or endTime, but not both.
            period: Used with startTime or endTime to specify the time range for the returned aggregated profile.
                Specify using the ISO 8601 format. For example, P1DT1H1M1S. To get the latest aggregated profile,
                specify only period.
            end_time: The end time of the requested profile. Specify using the ISO 8601 format. For example,
                2020-06-01T13:15:02.001Z represents 1 millisecond past June 1, 2020 1:15:02 PM UTC. If you specify
                endTime, then you must also specify period or startTime, but not both.
            max_depth: The maximum depth of the stacks in the code that is represented in the aggregated profile. For
                example, if CodeGuru Profiler finds a method A, which calls method B, which calls method C, which calls
                method D, then the depth is 4. If the maxDepth is set to 2, then the aggregated profile contains
                representations of methods A and B.
            accept: The format of the returned profiling data. The format maps to the Accept and Content-Type headers of
                the HTTP request. You can specify one of the following: or the default . application/json — standard
                JSON format application/x-amzn-ion — the Amazon Ion data format. For more information, see Amazon Ion.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ValidationException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_profile(
                profiling_group_name,
                start_time=start_time,
                period=period,
                end_time=end_time,
                max_depth=max_depth,
                accept=accept,
                request_options=request_options,
            ),
        )

    def list_profile_times(
        self,
        profiling_group_name: str,
        start_time: RFC3339DateTime,
        end_time: RFC3339DateTime,
        period: str,
        *,
        order_by: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListProfileTimesResponse:
        """Lists the start times of the available aggregated profiles of a profiling group for an aggregation period
        within the specified time range.

        Args:
            profiling_group_name: The name of the profiling group.
            start_time: The start time of the time range from which to list the profiles.
            end_time: The end time of the time range from which to list the profiles.
            period: The aggregation period. This specifies the period during which an aggregation profile collects
                posted agent profiles for a profiling group. There are 3 valid values. P1D — 1 day PT1H — 1 hour PT5M —
                5 minutes
            order_by: The order (ascending or descending by start time of the profile) to use when listing profiles.
                Defaults to TIMESTAMP_DESCENDING.
            max_results: The maximum number of profile time results returned by ListProfileTimes in paginated output.
                When this parameter is used, ListProfileTimes only returns maxResults results in a single page with a
                nextToken response element. The remaining results of the initial request can be seen by sending another
                ListProfileTimes request with the returned nextToken value.
            next_token: The nextToken value returned from a previous paginated ListProfileTimes request where maxResults
                was used and the results exceeded the value of that parameter. Pagination continues from the end of the
                previous results that returned the nextToken value. This token should be treated as an opaque identifier
                that is only used to retrieve the next items in a list and not for other programmatic purposes.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ValidationException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_profile_times(
                profiling_group_name,
                start_time,
                end_time,
                period,
                order_by=order_by,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def list_profiling_groups(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        include_description: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListProfilingGroupsResponse:
        """Returns a list of profiling groups. The profiling groups are returned as ProfilingGroupDescription objects.

        Args:
            next_token: The nextToken value returned from a previous paginated ListProfilingGroups request where
                maxResults was used and the results exceeded the value of that parameter. Pagination continues from the
                end of the previous results that returned the nextToken value. This token should be treated as an opaque
                identifier that is only used to retrieve the next items in a list and not for other programmatic
                purposes.
            max_results: The maximum number of profiling groups results returned by ListProfilingGroups in paginated
                output. When this parameter is used, ListProfilingGroups only returns maxResults results in a single
                page along with a nextToken response element. The remaining results of the initial request can be seen
                by sending another ListProfilingGroups request with the returned nextToken value.
            include_description: A Boolean value indicating whether to include a description. If true, then a list of
                ProfilingGroupDescription objects that contain detailed information about profiling groups is returned.
                If false, then a list of profiling group names is returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ThrottlingException ``error`` is ``ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_profiling_groups(
                next_token=next_token,
                max_results=max_results,
                include_description=include_description,
                request_options=request_options,
            ),
        )

    def post_agent_profile(
        self,
        profiling_group_name: str,
        *,
        profile_token: str | None = None,
        body: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Submits profiling data to an aggregated profile of a profiling group. To get an aggregated profile that is
        created with this profiling data, use GetProfile .

        Args:
            profiling_group_name: The name of the profiling group with the aggregated profile that receives the
                submitted profiling data.
            profile_token: Amazon CodeGuru Profiler uses this universally unique identifier (UUID) to prevent the
                accidental submission of duplicate profiling data if there are failures and retries.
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
            self._with_raw_response.post_agent_profile(
                profiling_group_name, profile_token=profile_token, body=body, request_options=request_options
            ),
        )

    def put_permission(
        self,
        profiling_group_name: str,
        action_group: str,
        *,
        body: ProfilingGroupsPolicyRequest | ProfilingGroupsPolicyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PutPermissionResponse:
        """Adds permissions to a profiling group's resource-based policy that are provided using an action group. If a
        profiling group doesn't have a resource-based policy, one is created for it using the permissions in the action
        group and the roles and users in the principals parameter. The one supported action group that can be added is
        agentPermission which grants ConfigureAgent and PostAgent permissions. For more information, see Resource-based
        policies in CodeGuru Profiler in the Amazon CodeGuru Profiler User Guide, ConfigureAgent , and PostAgentProfile
        . The first time you call PutPermission on a profiling group, do not specify a revisionId because it doesn't
        have a resource-based policy. Subsequent calls must provide a revisionId to specify which revision of the
        resource-based policy to add the permissions to. The response contains the profiling group's JSON-formatted
        resource policy.

        Args:
            profiling_group_name: The name of the profiling group to grant access to.
            action_group: Specifies an action group that contains permissions to add to a profiling group resource. One
                action group is supported, agentPermissions, which grants permission to perform actions required by the
                profiling agent, ConfigureAgent and PostAgentProfile permissions.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.put_permission(
                profiling_group_name, action_group, body=body, request_options=request_options
            ),
        )

    def remove_notification_channel(
        self, profiling_group_name: str, channel_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> RemoveNotificationChannelResponse:
        """Remove one anomaly notifications channel for a profiling group.

        Args:
            profiling_group_name: The name of the profiling group we want to change notification configuration for.
            channel_id: The id of the channel that we want to stop receiving notifications.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ValidationException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.remove_notification_channel(
                profiling_group_name, channel_id, request_options=request_options
            ),
        )

    def remove_permission(
        self,
        profiling_group_name: str,
        action_group: str,
        revision_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RemovePermissionResponse:
        """Removes permissions from a profiling group's resource-based policy that are provided using an action group.
        The one supported action group that can be removed is agentPermission which grants ConfigureAgent and PostAgent
        permissions. For more information, see Resource-based policies in CodeGuru Profiler in the Amazon CodeGuru
        Profiler User Guide, ConfigureAgent , and PostAgentProfile .

        Args:
            profiling_group_name: The name of the profiling group.
            action_group: Specifies an action group that contains the permissions to remove from a profiling group's
                resource-based policy. One action group is supported, agentPermissions, which grants ConfigureAgent and
                PostAgentProfile permissions.
            revision_id: A universally unique identifier (UUID) for the revision of the resource-based policy from which
                you want to remove permissions.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.remove_permission(
                profiling_group_name, action_group, revision_id, request_options=request_options
            ),
        )

    def update_profiling_group(
        self,
        profiling_group_name: str,
        *,
        body: ProfilingGroupsRequestUpdateProfilingGroup | ProfilingGroupsRequestUpdateProfilingGroupDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateProfilingGroupResponse:
        """Updates a profiling group.

        Args:
            profiling_group_name: The name of the profiling group to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.update_profiling_group(
                profiling_group_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> ProfilingGroupsWithRawResponse:
        return self._with_raw_response


class AsyncProfilingGroups:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncProfilingGroupsWithRawResponse(client, server, auth)

    async def add_notification_channels(
        self,
        profiling_group_name: str,
        *,
        body: (
            ProfilingGroupsNotificationConfigurationRequest | ProfilingGroupsNotificationConfigurationRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AddNotificationChannelsResponse:
        """Add up to 2 anomaly notifications channels for a profiling group.

        Args:
            profiling_group_name: The name of the profiling group that we are setting up notifications for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | ResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.add_notification_channels(
                profiling_group_name, body=body, request_options=request_options
            ),
        )

    async def batch_get_frame_metric_data(
        self,
        profiling_group_name: str,
        *,
        start_time: RFC3339DateTime | None = None,
        end_time: RFC3339DateTime | None = None,
        period: str | None = None,
        target_resolution: str | None = None,
        body: ProfilingGroupsFramesMetricsRequest | ProfilingGroupsFramesMetricsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchGetFrameMetricDataResponse:
        """Returns the time series of values for a requested list of frame metrics from a time period.

        Args:
            profiling_group_name: The name of the profiling group associated with the the frame metrics used to return
                the time series values.
            start_time: The start time of the time period for the frame metrics used to return the time series values.
                This is specified using the ISO 8601 format. For example, 2020-06-01T13:15:02.001Z represents 1
                millisecond past June 1, 2020 1:15:02 PM UTC.
            end_time: The end time of the time period for the returned time series values. This is specified using the
                ISO 8601 format. For example, 2020-06-01T13:15:02.001Z represents 1 millisecond past June 1, 2020
                1:15:02 PM UTC.
            period: The duration of the frame metrics used to return the time series values. Specify using the ISO 8601
                format. The maximum period duration is one day (PT24H or P1D).
            target_resolution: The requested resolution of time steps for the returned time series of values. If the
                requested target resolution is not available due to data not being retained we provide a best effort
                result by falling back to the most granular available resolution after the target resolution. There are
                3 valid values. P1D — 1 day PT1H — 1 hour PT5M — 5 minutes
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
            await self._with_raw_response.batch_get_frame_metric_data(
                profiling_group_name,
                start_time=start_time,
                end_time=end_time,
                period=period,
                target_resolution=target_resolution,
                body=body,
                request_options=request_options,
            ),
        )

    async def configure_agent(
        self,
        profiling_group_name: str,
        *,
        body: ProfilingGroupsConfigureAgentRequest | ProfilingGroupsConfigureAgentRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ConfigureAgentResponse:
        """Used by profiler agents to report their current state and to receive remote configuration updates. For
        example, ConfigureAgent can be used to tell an agent whether to profile or not and for how long to return
        profiling data.

        Args:
            profiling_group_name: The name of the profiling group for which the configured agent is collecting profiling
                data.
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
            await self._with_raw_response.configure_agent(
                profiling_group_name, body=body, request_options=request_options
            ),
        )

    async def create_profiling_group(
        self,
        client_token: str,
        *,
        body: ProfilingGroupsRequest | ProfilingGroupsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateProfilingGroupResponse:
        """Creates a profiling group.

        Args:
            client_token: Amazon CodeGuru Profiler uses this universally unique identifier (UUID) to prevent the
                accidental creation of duplicate profiling groups if there are failures and retries.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ServiceQuotaExceededException ThrottlingException
                ValidationException ``error`` is ``ValidationException | ServiceQuotaExceededException |
                ConflictException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_profiling_group(
                client_token, body=body, request_options=request_options
            ),
        )

    async def delete_profiling_group(
        self, profiling_group_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a profiling group.

        Args:
            profiling_group_name: The name of the profiling group to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_profiling_group(profiling_group_name, request_options=request_options)
        )

    async def describe_profiling_group(
        self, profiling_group_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeProfilingGroupResponse:
        """Returns a ProfilingGroupDescription object that contains information about the requested profiling group.

        Args:
            profiling_group_name: The name of the profiling group to get information about.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ValidationException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_profiling_group(
                profiling_group_name, request_options=request_options
            ),
        )

    async def get_notification_configuration(
        self, profiling_group_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetNotificationConfigurationResponse:
        """Get the current configuration for anomaly notifications for a profiling group.

        Args:
            profiling_group_name: The name of the profiling group we want to get the notification configuration for.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ValidationException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_notification_configuration(
                profiling_group_name, request_options=request_options
            ),
        )

    async def get_policy(
        self, profiling_group_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetPolicyResponse:
        """Returns the JSON-formatted resource-based policy on a profiling group.

        Args:
            profiling_group_name: The name of the profiling group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ``error`` is
                ``ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_policy(profiling_group_name, request_options=request_options))

    async def get_profile(
        self,
        profiling_group_name: str,
        *,
        start_time: RFC3339DateTime | None = None,
        period: str | None = None,
        end_time: RFC3339DateTime | None = None,
        max_depth: int | None = None,
        accept: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetProfileResponse:
        """Gets the aggregated profile of a profiling group for a specified time range. Amazon CodeGuru Profiler
        collects posted agent profiles for a profiling group into aggregated profiles. Because aggregated profiles
        expire over time GetProfile is not idempotent. Specify the time range for the requested aggregated profile using
        1 or 2 of the following parameters: startTime, endTime, period. The maximum time range allowed is 7 days. If you
        specify all 3 parameters, an exception is thrown. If you specify only period, the latest aggregated profile is
        returned. Aggregated profiles are available with aggregation periods of 5 minutes, 1 hour, and 1 day, aligned to
        UTC. The aggregation period of an aggregated profile determines how long it is retained. For more information,
        see AggregatedProfileTime . The aggregated profile's aggregation period determines how long it is retained by
        CodeGuru Profiler. If the aggregation period is 5 minutes, the aggregated profile is retained for 15 days. If
        the aggregation period is 1 hour, the aggregated profile is retained for 60 days. If the aggregation period is 1
        day, the aggregated profile is retained for 3 years. There are two use cases for calling GetProfi

        Args:
            profiling_group_name: The name of the profiling group to get.
            start_time: The start time of the profile to get. Specify using the ISO 8601 format. For example,
                2020-06-01T13:15:02.001Z represents 1 millisecond past June 1, 2020 1:15:02 PM UTC. If you specify
                startTime, then you must also specify period or endTime, but not both.
            period: Used with startTime or endTime to specify the time range for the returned aggregated profile.
                Specify using the ISO 8601 format. For example, P1DT1H1M1S. To get the latest aggregated profile,
                specify only period.
            end_time: The end time of the requested profile. Specify using the ISO 8601 format. For example,
                2020-06-01T13:15:02.001Z represents 1 millisecond past June 1, 2020 1:15:02 PM UTC. If you specify
                endTime, then you must also specify period or startTime, but not both.
            max_depth: The maximum depth of the stacks in the code that is represented in the aggregated profile. For
                example, if CodeGuru Profiler finds a method A, which calls method B, which calls method C, which calls
                method D, then the depth is 4. If the maxDepth is set to 2, then the aggregated profile contains
                representations of methods A and B.
            accept: The format of the returned profiling data. The format maps to the Accept and Content-Type headers of
                the HTTP request. You can specify one of the following: or the default . application/json — standard
                JSON format application/x-amzn-ion — the Amazon Ion data format. For more information, see Amazon Ion.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ValidationException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_profile(
                profiling_group_name,
                start_time=start_time,
                period=period,
                end_time=end_time,
                max_depth=max_depth,
                accept=accept,
                request_options=request_options,
            ),
        )

    async def list_profile_times(
        self,
        profiling_group_name: str,
        start_time: RFC3339DateTime,
        end_time: RFC3339DateTime,
        period: str,
        *,
        order_by: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListProfileTimesResponse:
        """Lists the start times of the available aggregated profiles of a profiling group for an aggregation period
        within the specified time range.

        Args:
            profiling_group_name: The name of the profiling group.
            start_time: The start time of the time range from which to list the profiles.
            end_time: The end time of the time range from which to list the profiles.
            period: The aggregation period. This specifies the period during which an aggregation profile collects
                posted agent profiles for a profiling group. There are 3 valid values. P1D — 1 day PT1H — 1 hour PT5M —
                5 minutes
            order_by: The order (ascending or descending by start time of the profile) to use when listing profiles.
                Defaults to TIMESTAMP_DESCENDING.
            max_results: The maximum number of profile time results returned by ListProfileTimes in paginated output.
                When this parameter is used, ListProfileTimes only returns maxResults results in a single page with a
                nextToken response element. The remaining results of the initial request can be seen by sending another
                ListProfileTimes request with the returned nextToken value.
            next_token: The nextToken value returned from a previous paginated ListProfileTimes request where maxResults
                was used and the results exceeded the value of that parameter. Pagination continues from the end of the
                previous results that returned the nextToken value. This token should be treated as an opaque identifier
                that is only used to retrieve the next items in a list and not for other programmatic purposes.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ValidationException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_profile_times(
                profiling_group_name,
                start_time,
                end_time,
                period,
                order_by=order_by,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def list_profiling_groups(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        include_description: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListProfilingGroupsResponse:
        """Returns a list of profiling groups. The profiling groups are returned as ProfilingGroupDescription objects.

        Args:
            next_token: The nextToken value returned from a previous paginated ListProfilingGroups request where
                maxResults was used and the results exceeded the value of that parameter. Pagination continues from the
                end of the previous results that returned the nextToken value. This token should be treated as an opaque
                identifier that is only used to retrieve the next items in a list and not for other programmatic
                purposes.
            max_results: The maximum number of profiling groups results returned by ListProfilingGroups in paginated
                output. When this parameter is used, ListProfilingGroups only returns maxResults results in a single
                page along with a nextToken response element. The remaining results of the initial request can be seen
                by sending another ListProfilingGroups request with the returned nextToken value.
            include_description: A Boolean value indicating whether to include a description. If true, then a list of
                ProfilingGroupDescription objects that contain detailed information about profiling groups is returned.
                If false, then a list of profiling group names is returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ThrottlingException ``error`` is ``ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_profiling_groups(
                next_token=next_token,
                max_results=max_results,
                include_description=include_description,
                request_options=request_options,
            ),
        )

    async def post_agent_profile(
        self,
        profiling_group_name: str,
        *,
        profile_token: str | None = None,
        body: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Submits profiling data to an aggregated profile of a profiling group. To get an aggregated profile that is
        created with this profiling data, use GetProfile .

        Args:
            profiling_group_name: The name of the profiling group with the aggregated profile that receives the
                submitted profiling data.
            profile_token: Amazon CodeGuru Profiler uses this universally unique identifier (UUID) to prevent the
                accidental submission of duplicate profiling data if there are failures and retries.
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
            await self._with_raw_response.post_agent_profile(
                profiling_group_name, profile_token=profile_token, body=body, request_options=request_options
            ),
        )

    async def put_permission(
        self,
        profiling_group_name: str,
        action_group: str,
        *,
        body: ProfilingGroupsPolicyRequest | ProfilingGroupsPolicyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PutPermissionResponse:
        """Adds permissions to a profiling group's resource-based policy that are provided using an action group. If a
        profiling group doesn't have a resource-based policy, one is created for it using the permissions in the action
        group and the roles and users in the principals parameter. The one supported action group that can be added is
        agentPermission which grants ConfigureAgent and PostAgent permissions. For more information, see Resource-based
        policies in CodeGuru Profiler in the Amazon CodeGuru Profiler User Guide, ConfigureAgent , and PostAgentProfile
        . The first time you call PutPermission on a profiling group, do not specify a revisionId because it doesn't
        have a resource-based policy. Subsequent calls must provide a revisionId to specify which revision of the
        resource-based policy to add the permissions to. The response contains the profiling group's JSON-formatted
        resource policy.

        Args:
            profiling_group_name: The name of the profiling group to grant access to.
            action_group: Specifies an action group that contains permissions to add to a profiling group resource. One
                action group is supported, agentPermissions, which grants permission to perform actions required by the
                profiling agent, ConfigureAgent and PostAgentProfile permissions.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.put_permission(
                profiling_group_name, action_group, body=body, request_options=request_options
            ),
        )

    async def remove_notification_channel(
        self, profiling_group_name: str, channel_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> RemoveNotificationChannelResponse:
        """Remove one anomaly notifications channel for a profiling group.

        Args:
            profiling_group_name: The name of the profiling group we want to change notification configuration for.
            channel_id: The id of the channel that we want to stop receiving notifications.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ValidationException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.remove_notification_channel(
                profiling_group_name, channel_id, request_options=request_options
            ),
        )

    async def remove_permission(
        self,
        profiling_group_name: str,
        action_group: str,
        revision_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RemovePermissionResponse:
        """Removes permissions from a profiling group's resource-based policy that are provided using an action group.
        The one supported action group that can be removed is agentPermission which grants ConfigureAgent and PostAgent
        permissions. For more information, see Resource-based policies in CodeGuru Profiler in the Amazon CodeGuru
        Profiler User Guide, ConfigureAgent , and PostAgentProfile .

        Args:
            profiling_group_name: The name of the profiling group.
            action_group: Specifies an action group that contains the permissions to remove from a profiling group's
                resource-based policy. One action group is supported, agentPermissions, which grants ConfigureAgent and
                PostAgentProfile permissions.
            revision_id: A universally unique identifier (UUID) for the revision of the resource-based policy from which
                you want to remove permissions.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.remove_permission(
                profiling_group_name, action_group, revision_id, request_options=request_options
            ),
        )

    async def update_profiling_group(
        self,
        profiling_group_name: str,
        *,
        body: ProfilingGroupsRequestUpdateProfilingGroup | ProfilingGroupsRequestUpdateProfilingGroupDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateProfilingGroupResponse:
        """Updates a profiling group.

        Args:
            profiling_group_name: The name of the profiling group to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_profiling_group(
                profiling_group_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncProfilingGroupsWithRawResponse:
        return self._with_raw_response


class ProfilingGroupsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def add_notification_channels(
        self,
        profiling_group_name: str,
        *,
        body: (
            ProfilingGroupsNotificationConfigurationRequest | ProfilingGroupsNotificationConfigurationRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AddNotificationChannelsResponse, AddNotificationChannelsErrorBody]:
        """Add up to 2 anomaly notifications channels for a profiling group.

        Args:
            profiling_group_name: The name of the profiling group that we are setting up notifications for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/profilingGroups/{profilingGroupName}/notificationConfiguration"),
            path_params=[param[str]("profilingGroupName", profiling_group_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    ProfilingGroupsNotificationConfigurationRequest
                    | ProfilingGroupsNotificationConfigurationRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[AddNotificationChannelsResponse],
            error_mapper=add_notification_channels_error_mapper,
            request_options=request_options,
        )

    def batch_get_frame_metric_data(
        self,
        profiling_group_name: str,
        *,
        start_time: RFC3339DateTime | None = None,
        end_time: RFC3339DateTime | None = None,
        period: str | None = None,
        target_resolution: str | None = None,
        body: ProfilingGroupsFramesMetricsRequest | ProfilingGroupsFramesMetricsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchGetFrameMetricDataResponse, BatchGetFrameMetricDataErrorBody]:
        """Returns the time series of values for a requested list of frame metrics from a time period.

        Args:
            profiling_group_name: The name of the profiling group associated with the the frame metrics used to return
                the time series values.
            start_time: The start time of the time period for the frame metrics used to return the time series values.
                This is specified using the ISO 8601 format. For example, 2020-06-01T13:15:02.001Z represents 1
                millisecond past June 1, 2020 1:15:02 PM UTC.
            end_time: The end time of the time period for the returned time series values. This is specified using the
                ISO 8601 format. For example, 2020-06-01T13:15:02.001Z represents 1 millisecond past June 1, 2020
                1:15:02 PM UTC.
            period: The duration of the frame metrics used to return the time series values. Specify using the ISO 8601
                format. The maximum period duration is one day (PT24H or P1D).
            target_resolution: The requested resolution of time steps for the returned time series of values. If the
                requested target resolution is not available due to data not being retained we provide a best effort
                result by falling back to the most granular available resolution after the target resolution. There are
                3 valid values. P1D — 1 day PT1H — 1 hour PT5M — 5 minutes
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/profilingGroups/{profilingGroupName}/frames/-/metrics"),
            path_params=[param[str]("profilingGroupName", profiling_group_name)],
            query_params=[
                param[RFC3339DateTime | None]("startTime", start_time),
                param[RFC3339DateTime | None]("endTime", end_time),
                param[str | None]("period", period),
                param[str | None]("targetResolution", target_resolution),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ProfilingGroupsFramesMetricsRequest | ProfilingGroupsFramesMetricsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchGetFrameMetricDataResponse],
            error_mapper=batch_get_frame_metric_data_error_mapper,
            request_options=request_options,
        )

    def configure_agent(
        self,
        profiling_group_name: str,
        *,
        body: ProfilingGroupsConfigureAgentRequest | ProfilingGroupsConfigureAgentRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ConfigureAgentResponse, ConfigureAgentErrorBody]:
        """Used by profiler agents to report their current state and to receive remote configuration updates. For
        example, ConfigureAgent can be used to tell an agent whether to profile or not and for how long to return
        profiling data.

        Args:
            profiling_group_name: The name of the profiling group for which the configured agent is collecting profiling
                data.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/profilingGroups/{profilingGroupName}/configureAgent"),
            path_params=[param[str]("profilingGroupName", profiling_group_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ProfilingGroupsConfigureAgentRequest | ProfilingGroupsConfigureAgentRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ConfigureAgentResponse],
            error_mapper=configure_agent_error_mapper,
            request_options=request_options,
        )

    def create_profiling_group(
        self,
        client_token: str,
        *,
        body: ProfilingGroupsRequest | ProfilingGroupsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateProfilingGroupResponse, CreateProfilingGroupErrorBody]:
        """Creates a profiling group.

        Args:
            client_token: Amazon CodeGuru Profiler uses this universally unique identifier (UUID) to prevent the
                accidental creation of duplicate profiling groups if there are failures and retries.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/profilingGroups"),
            query_params=[param[str]("clientToken", client_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ProfilingGroupsRequest | ProfilingGroupsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateProfilingGroupResponse],
            error_mapper=create_profiling_group_error_mapper,
            request_options=request_options,
        )

    def delete_profiling_group(
        self, profiling_group_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteProfilingGroupErrorBody]:
        """Deletes a profiling group.

        Args:
            profiling_group_name: The name of the profiling group to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/profilingGroups/{profilingGroupName}"),
            path_params=[param[str]("profilingGroupName", profiling_group_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_profiling_group_error_mapper,
            request_options=request_options,
        )

    def describe_profiling_group(
        self, profiling_group_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeProfilingGroupResponse, DescribeProfilingGroupErrorBody]:
        """Returns a ProfilingGroupDescription object that contains information about the requested profiling group.

        Args:
            profiling_group_name: The name of the profiling group to get information about.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/profilingGroups/{profilingGroupName}"),
            path_params=[param[str]("profilingGroupName", profiling_group_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeProfilingGroupResponse],
            error_mapper=describe_profiling_group_error_mapper,
            request_options=request_options,
        )

    def get_notification_configuration(
        self, profiling_group_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetNotificationConfigurationResponse, GetNotificationConfigurationErrorBody]:
        """Get the current configuration for anomaly notifications for a profiling group.

        Args:
            profiling_group_name: The name of the profiling group we want to get the notification configuration for.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/profilingGroups/{profilingGroupName}/notificationConfiguration"),
            path_params=[param[str]("profilingGroupName", profiling_group_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetNotificationConfigurationResponse],
            error_mapper=get_notification_configuration_error_mapper,
            request_options=request_options,
        )

    def get_policy(
        self, profiling_group_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetPolicyResponse, GetPolicyErrorBody]:
        """Returns the JSON-formatted resource-based policy on a profiling group.

        Args:
            profiling_group_name: The name of the profiling group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/profilingGroups/{profilingGroupName}/policy"),
            path_params=[param[str]("profilingGroupName", profiling_group_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetPolicyResponse],
            error_mapper=get_policy_error_mapper,
            request_options=request_options,
        )

    def get_profile(
        self,
        profiling_group_name: str,
        *,
        start_time: RFC3339DateTime | None = None,
        period: str | None = None,
        end_time: RFC3339DateTime | None = None,
        max_depth: int | None = None,
        accept: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetProfileResponse, GetProfileErrorBody]:
        """Gets the aggregated profile of a profiling group for a specified time range. Amazon CodeGuru Profiler
        collects posted agent profiles for a profiling group into aggregated profiles. Because aggregated profiles
        expire over time GetProfile is not idempotent. Specify the time range for the requested aggregated profile using
        1 or 2 of the following parameters: startTime, endTime, period. The maximum time range allowed is 7 days. If you
        specify all 3 parameters, an exception is thrown. If you specify only period, the latest aggregated profile is
        returned. Aggregated profiles are available with aggregation periods of 5 minutes, 1 hour, and 1 day, aligned to
        UTC. The aggregation period of an aggregated profile determines how long it is retained. For more information,
        see AggregatedProfileTime . The aggregated profile's aggregation period determines how long it is retained by
        CodeGuru Profiler. If the aggregation period is 5 minutes, the aggregated profile is retained for 15 days. If
        the aggregation period is 1 hour, the aggregated profile is retained for 60 days. If the aggregation period is 1
        day, the aggregated profile is retained for 3 years. There are two use cases for calling GetProfi

        Args:
            profiling_group_name: The name of the profiling group to get.
            start_time: The start time of the profile to get. Specify using the ISO 8601 format. For example,
                2020-06-01T13:15:02.001Z represents 1 millisecond past June 1, 2020 1:15:02 PM UTC. If you specify
                startTime, then you must also specify period or endTime, but not both.
            period: Used with startTime or endTime to specify the time range for the returned aggregated profile.
                Specify using the ISO 8601 format. For example, P1DT1H1M1S. To get the latest aggregated profile,
                specify only period.
            end_time: The end time of the requested profile. Specify using the ISO 8601 format. For example,
                2020-06-01T13:15:02.001Z represents 1 millisecond past June 1, 2020 1:15:02 PM UTC. If you specify
                endTime, then you must also specify period or startTime, but not both.
            max_depth: The maximum depth of the stacks in the code that is represented in the aggregated profile. For
                example, if CodeGuru Profiler finds a method A, which calls method B, which calls method C, which calls
                method D, then the depth is 4. If the maxDepth is set to 2, then the aggregated profile contains
                representations of methods A and B.
            accept: The format of the returned profiling data. The format maps to the Accept and Content-Type headers of
                the HTTP request. You can specify one of the following: or the default . application/json — standard
                JSON format application/x-amzn-ion — the Amazon Ion data format. For more information, see Amazon Ion.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/profilingGroups/{profilingGroupName}/profile"),
            path_params=[param[str]("profilingGroupName", profiling_group_name)],
            query_params=[
                param[RFC3339DateTime | None]("startTime", start_time),
                param[str | None]("period", period),
                param[RFC3339DateTime | None]("endTime", end_time),
                param[int | None]("maxDepth", max_depth),
            ],
            headers=[param[str | None]("Accept", accept)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetProfileResponse],
            error_mapper=get_profile_error_mapper,
            request_options=request_options,
        )

    def list_profile_times(
        self,
        profiling_group_name: str,
        start_time: RFC3339DateTime,
        end_time: RFC3339DateTime,
        period: str,
        *,
        order_by: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListProfileTimesResponse, ListProfileTimesErrorBody]:
        """Lists the start times of the available aggregated profiles of a profiling group for an aggregation period
        within the specified time range.

        Args:
            profiling_group_name: The name of the profiling group.
            start_time: The start time of the time range from which to list the profiles.
            end_time: The end time of the time range from which to list the profiles.
            period: The aggregation period. This specifies the period during which an aggregation profile collects
                posted agent profiles for a profiling group. There are 3 valid values. P1D — 1 day PT1H — 1 hour PT5M —
                5 minutes
            order_by: The order (ascending or descending by start time of the profile) to use when listing profiles.
                Defaults to TIMESTAMP_DESCENDING.
            max_results: The maximum number of profile time results returned by ListProfileTimes in paginated output.
                When this parameter is used, ListProfileTimes only returns maxResults results in a single page with a
                nextToken response element. The remaining results of the initial request can be seen by sending another
                ListProfileTimes request with the returned nextToken value.
            next_token: The nextToken value returned from a previous paginated ListProfileTimes request where maxResults
                was used and the results exceeded the value of that parameter. Pagination continues from the end of the
                previous results that returned the nextToken value. This token should be treated as an opaque identifier
                that is only used to retrieve the next items in a list and not for other programmatic purposes.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/profilingGroups/{profilingGroupName}/profileTimes"),
            path_params=[param[str]("profilingGroupName", profiling_group_name)],
            query_params=[
                param[RFC3339DateTime]("startTime", start_time),
                param[RFC3339DateTime]("endTime", end_time),
                param[str]("period", period),
                param[str | None]("orderBy", order_by),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListProfileTimesResponse],
            error_mapper=list_profile_times_error_mapper,
            request_options=request_options,
        )

    def list_profiling_groups(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        include_description: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListProfilingGroupsResponse, ListProfilingGroupsErrorBody]:
        """Returns a list of profiling groups. The profiling groups are returned as ProfilingGroupDescription objects.

        Args:
            next_token: The nextToken value returned from a previous paginated ListProfilingGroups request where
                maxResults was used and the results exceeded the value of that parameter. Pagination continues from the
                end of the previous results that returned the nextToken value. This token should be treated as an opaque
                identifier that is only used to retrieve the next items in a list and not for other programmatic
                purposes.
            max_results: The maximum number of profiling groups results returned by ListProfilingGroups in paginated
                output. When this parameter is used, ListProfilingGroups only returns maxResults results in a single
                page along with a nextToken response element. The remaining results of the initial request can be seen
                by sending another ListProfilingGroups request with the returned nextToken value.
            include_description: A Boolean value indicating whether to include a description. If true, then a list of
                ProfilingGroupDescription objects that contain detailed information about profiling groups is returned.
                If false, then a list of profiling group names is returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/profilingGroups"),
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[bool | None]("includeDescription", include_description),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListProfilingGroupsResponse],
            error_mapper=list_profiling_groups_error_mapper,
            request_options=request_options,
        )

    def post_agent_profile(
        self,
        profiling_group_name: str,
        *,
        profile_token: str | None = None,
        body: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], PostAgentProfileErrorBody]:
        """Submits profiling data to an aggregated profile of a profiling group. To get an aggregated profile that is
        created with this profiling data, use GetProfile .

        Args:
            profiling_group_name: The name of the profiling group with the aggregated profile that receives the
                submitted profiling data.
            profile_token: Amazon CodeGuru Profiler uses this universally unique identifier (UUID) to prevent the
                accidental submission of duplicate profiling data if there are failures and retries.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/profilingGroups/{profilingGroupName}/agentProfile"),
            path_params=[param[str]("profilingGroupName", profiling_group_name)],
            query_params=[param[str | None]("profileToken", profile_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[str | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=post_agent_profile_error_mapper,
            request_options=request_options,
        )

    def put_permission(
        self,
        profiling_group_name: str,
        action_group: str,
        *,
        body: ProfilingGroupsPolicyRequest | ProfilingGroupsPolicyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PutPermissionResponse, PutPermissionErrorBody]:
        """Adds permissions to a profiling group's resource-based policy that are provided using an action group. If a
        profiling group doesn't have a resource-based policy, one is created for it using the permissions in the action
        group and the roles and users in the principals parameter. The one supported action group that can be added is
        agentPermission which grants ConfigureAgent and PostAgent permissions. For more information, see Resource-based
        policies in CodeGuru Profiler in the Amazon CodeGuru Profiler User Guide, ConfigureAgent , and PostAgentProfile
        . The first time you call PutPermission on a profiling group, do not specify a revisionId because it doesn't
        have a resource-based policy. Subsequent calls must provide a revisionId to specify which revision of the
        resource-based policy to add the permissions to. The response contains the profiling group's JSON-formatted
        resource policy.

        Args:
            profiling_group_name: The name of the profiling group to grant access to.
            action_group: Specifies an action group that contains permissions to add to a profiling group resource. One
                action group is supported, agentPermissions, which grants permission to perform actions required by the
                profiling agent, ConfigureAgent and PostAgentProfile permissions.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/profilingGroups/{profilingGroupName}/policy/{actionGroup}"),
            path_params=[
                param[str]("profilingGroupName", profiling_group_name),
                param[str]("actionGroup", action_group),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ProfilingGroupsPolicyRequest | ProfilingGroupsPolicyRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[PutPermissionResponse],
            error_mapper=put_permission_error_mapper,
            request_options=request_options,
        )

    def remove_notification_channel(
        self, profiling_group_name: str, channel_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[RemoveNotificationChannelResponse, RemoveNotificationChannelErrorBody]:
        """Remove one anomaly notifications channel for a profiling group.

        Args:
            profiling_group_name: The name of the profiling group we want to change notification configuration for.
            channel_id: The id of the channel that we want to stop receiving notifications.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/profilingGroups/{profilingGroupName}/notificationConfiguration/{channelId}"
            ),
            path_params=[param[str]("profilingGroupName", profiling_group_name), param[str]("channelId", channel_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[RemoveNotificationChannelResponse],
            error_mapper=remove_notification_channel_error_mapper,
            request_options=request_options,
        )

    def remove_permission(
        self,
        profiling_group_name: str,
        action_group: str,
        revision_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RemovePermissionResponse, RemovePermissionErrorBody]:
        """Removes permissions from a profiling group's resource-based policy that are provided using an action group.
        The one supported action group that can be removed is agentPermission which grants ConfigureAgent and PostAgent
        permissions. For more information, see Resource-based policies in CodeGuru Profiler in the Amazon CodeGuru
        Profiler User Guide, ConfigureAgent , and PostAgentProfile .

        Args:
            profiling_group_name: The name of the profiling group.
            action_group: Specifies an action group that contains the permissions to remove from a profiling group's
                resource-based policy. One action group is supported, agentPermissions, which grants ConfigureAgent and
                PostAgentProfile permissions.
            revision_id: A universally unique identifier (UUID) for the revision of the resource-based policy from which
                you want to remove permissions.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/profilingGroups/{profilingGroupName}/policy/{actionGroup}"),
            path_params=[
                param[str]("profilingGroupName", profiling_group_name),
                param[str]("actionGroup", action_group),
            ],
            query_params=[param[str]("revisionId", revision_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[RemovePermissionResponse],
            error_mapper=remove_permission_error_mapper,
            request_options=request_options,
        )

    def update_profiling_group(
        self,
        profiling_group_name: str,
        *,
        body: ProfilingGroupsRequestUpdateProfilingGroup | ProfilingGroupsRequestUpdateProfilingGroupDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateProfilingGroupResponse, UpdateProfilingGroupErrorBody]:
        """Updates a profiling group.

        Args:
            profiling_group_name: The name of the profiling group to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/profilingGroups/{profilingGroupName}"),
            path_params=[param[str]("profilingGroupName", profiling_group_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                ProfilingGroupsRequestUpdateProfilingGroup | ProfilingGroupsRequestUpdateProfilingGroupDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateProfilingGroupResponse],
            error_mapper=update_profiling_group_error_mapper,
            request_options=request_options,
        )


class AsyncProfilingGroupsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def add_notification_channels(
        self,
        profiling_group_name: str,
        *,
        body: (
            ProfilingGroupsNotificationConfigurationRequest | ProfilingGroupsNotificationConfigurationRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AddNotificationChannelsResponse, AddNotificationChannelsErrorBody]:
        """Add up to 2 anomaly notifications channels for a profiling group.

        Args:
            profiling_group_name: The name of the profiling group that we are setting up notifications for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/profilingGroups/{profilingGroupName}/notificationConfiguration"),
            path_params=[param[str]("profilingGroupName", profiling_group_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    ProfilingGroupsNotificationConfigurationRequest
                    | ProfilingGroupsNotificationConfigurationRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[AddNotificationChannelsResponse],
            error_mapper=add_notification_channels_error_mapper,
            request_options=request_options,
        )

    async def batch_get_frame_metric_data(
        self,
        profiling_group_name: str,
        *,
        start_time: RFC3339DateTime | None = None,
        end_time: RFC3339DateTime | None = None,
        period: str | None = None,
        target_resolution: str | None = None,
        body: ProfilingGroupsFramesMetricsRequest | ProfilingGroupsFramesMetricsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchGetFrameMetricDataResponse, BatchGetFrameMetricDataErrorBody]:
        """Returns the time series of values for a requested list of frame metrics from a time period.

        Args:
            profiling_group_name: The name of the profiling group associated with the the frame metrics used to return
                the time series values.
            start_time: The start time of the time period for the frame metrics used to return the time series values.
                This is specified using the ISO 8601 format. For example, 2020-06-01T13:15:02.001Z represents 1
                millisecond past June 1, 2020 1:15:02 PM UTC.
            end_time: The end time of the time period for the returned time series values. This is specified using the
                ISO 8601 format. For example, 2020-06-01T13:15:02.001Z represents 1 millisecond past June 1, 2020
                1:15:02 PM UTC.
            period: The duration of the frame metrics used to return the time series values. Specify using the ISO 8601
                format. The maximum period duration is one day (PT24H or P1D).
            target_resolution: The requested resolution of time steps for the returned time series of values. If the
                requested target resolution is not available due to data not being retained we provide a best effort
                result by falling back to the most granular available resolution after the target resolution. There are
                3 valid values. P1D — 1 day PT1H — 1 hour PT5M — 5 minutes
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/profilingGroups/{profilingGroupName}/frames/-/metrics"),
            path_params=[param[str]("profilingGroupName", profiling_group_name)],
            query_params=[
                param[RFC3339DateTime | None]("startTime", start_time),
                param[RFC3339DateTime | None]("endTime", end_time),
                param[str | None]("period", period),
                param[str | None]("targetResolution", target_resolution),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ProfilingGroupsFramesMetricsRequest | ProfilingGroupsFramesMetricsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchGetFrameMetricDataResponse],
            error_mapper=batch_get_frame_metric_data_error_mapper,
            request_options=request_options,
        )

    async def configure_agent(
        self,
        profiling_group_name: str,
        *,
        body: ProfilingGroupsConfigureAgentRequest | ProfilingGroupsConfigureAgentRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ConfigureAgentResponse, ConfigureAgentErrorBody]:
        """Used by profiler agents to report their current state and to receive remote configuration updates. For
        example, ConfigureAgent can be used to tell an agent whether to profile or not and for how long to return
        profiling data.

        Args:
            profiling_group_name: The name of the profiling group for which the configured agent is collecting profiling
                data.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/profilingGroups/{profilingGroupName}/configureAgent"),
            path_params=[param[str]("profilingGroupName", profiling_group_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ProfilingGroupsConfigureAgentRequest | ProfilingGroupsConfigureAgentRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ConfigureAgentResponse],
            error_mapper=configure_agent_error_mapper,
            request_options=request_options,
        )

    async def create_profiling_group(
        self,
        client_token: str,
        *,
        body: ProfilingGroupsRequest | ProfilingGroupsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateProfilingGroupResponse, CreateProfilingGroupErrorBody]:
        """Creates a profiling group.

        Args:
            client_token: Amazon CodeGuru Profiler uses this universally unique identifier (UUID) to prevent the
                accidental creation of duplicate profiling groups if there are failures and retries.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/profilingGroups"),
            query_params=[param[str]("clientToken", client_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ProfilingGroupsRequest | ProfilingGroupsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateProfilingGroupResponse],
            error_mapper=create_profiling_group_error_mapper,
            request_options=request_options,
        )

    async def delete_profiling_group(
        self, profiling_group_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteProfilingGroupErrorBody]:
        """Deletes a profiling group.

        Args:
            profiling_group_name: The name of the profiling group to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/profilingGroups/{profilingGroupName}"),
            path_params=[param[str]("profilingGroupName", profiling_group_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_profiling_group_error_mapper,
            request_options=request_options,
        )

    async def describe_profiling_group(
        self, profiling_group_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeProfilingGroupResponse, DescribeProfilingGroupErrorBody]:
        """Returns a ProfilingGroupDescription object that contains information about the requested profiling group.

        Args:
            profiling_group_name: The name of the profiling group to get information about.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/profilingGroups/{profilingGroupName}"),
            path_params=[param[str]("profilingGroupName", profiling_group_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeProfilingGroupResponse],
            error_mapper=describe_profiling_group_error_mapper,
            request_options=request_options,
        )

    async def get_notification_configuration(
        self, profiling_group_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetNotificationConfigurationResponse, GetNotificationConfigurationErrorBody]:
        """Get the current configuration for anomaly notifications for a profiling group.

        Args:
            profiling_group_name: The name of the profiling group we want to get the notification configuration for.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/profilingGroups/{profilingGroupName}/notificationConfiguration"),
            path_params=[param[str]("profilingGroupName", profiling_group_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetNotificationConfigurationResponse],
            error_mapper=get_notification_configuration_error_mapper,
            request_options=request_options,
        )

    async def get_policy(
        self, profiling_group_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetPolicyResponse, GetPolicyErrorBody]:
        """Returns the JSON-formatted resource-based policy on a profiling group.

        Args:
            profiling_group_name: The name of the profiling group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/profilingGroups/{profilingGroupName}/policy"),
            path_params=[param[str]("profilingGroupName", profiling_group_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetPolicyResponse],
            error_mapper=get_policy_error_mapper,
            request_options=request_options,
        )

    async def get_profile(
        self,
        profiling_group_name: str,
        *,
        start_time: RFC3339DateTime | None = None,
        period: str | None = None,
        end_time: RFC3339DateTime | None = None,
        max_depth: int | None = None,
        accept: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetProfileResponse, GetProfileErrorBody]:
        """Gets the aggregated profile of a profiling group for a specified time range. Amazon CodeGuru Profiler
        collects posted agent profiles for a profiling group into aggregated profiles. Because aggregated profiles
        expire over time GetProfile is not idempotent. Specify the time range for the requested aggregated profile using
        1 or 2 of the following parameters: startTime, endTime, period. The maximum time range allowed is 7 days. If you
        specify all 3 parameters, an exception is thrown. If you specify only period, the latest aggregated profile is
        returned. Aggregated profiles are available with aggregation periods of 5 minutes, 1 hour, and 1 day, aligned to
        UTC. The aggregation period of an aggregated profile determines how long it is retained. For more information,
        see AggregatedProfileTime . The aggregated profile's aggregation period determines how long it is retained by
        CodeGuru Profiler. If the aggregation period is 5 minutes, the aggregated profile is retained for 15 days. If
        the aggregation period is 1 hour, the aggregated profile is retained for 60 days. If the aggregation period is 1
        day, the aggregated profile is retained for 3 years. There are two use cases for calling GetProfi

        Args:
            profiling_group_name: The name of the profiling group to get.
            start_time: The start time of the profile to get. Specify using the ISO 8601 format. For example,
                2020-06-01T13:15:02.001Z represents 1 millisecond past June 1, 2020 1:15:02 PM UTC. If you specify
                startTime, then you must also specify period or endTime, but not both.
            period: Used with startTime or endTime to specify the time range for the returned aggregated profile.
                Specify using the ISO 8601 format. For example, P1DT1H1M1S. To get the latest aggregated profile,
                specify only period.
            end_time: The end time of the requested profile. Specify using the ISO 8601 format. For example,
                2020-06-01T13:15:02.001Z represents 1 millisecond past June 1, 2020 1:15:02 PM UTC. If you specify
                endTime, then you must also specify period or startTime, but not both.
            max_depth: The maximum depth of the stacks in the code that is represented in the aggregated profile. For
                example, if CodeGuru Profiler finds a method A, which calls method B, which calls method C, which calls
                method D, then the depth is 4. If the maxDepth is set to 2, then the aggregated profile contains
                representations of methods A and B.
            accept: The format of the returned profiling data. The format maps to the Accept and Content-Type headers of
                the HTTP request. You can specify one of the following: or the default . application/json — standard
                JSON format application/x-amzn-ion — the Amazon Ion data format. For more information, see Amazon Ion.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/profilingGroups/{profilingGroupName}/profile"),
            path_params=[param[str]("profilingGroupName", profiling_group_name)],
            query_params=[
                param[RFC3339DateTime | None]("startTime", start_time),
                param[str | None]("period", period),
                param[RFC3339DateTime | None]("endTime", end_time),
                param[int | None]("maxDepth", max_depth),
            ],
            headers=[param[str | None]("Accept", accept)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetProfileResponse],
            error_mapper=get_profile_error_mapper,
            request_options=request_options,
        )

    async def list_profile_times(
        self,
        profiling_group_name: str,
        start_time: RFC3339DateTime,
        end_time: RFC3339DateTime,
        period: str,
        *,
        order_by: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListProfileTimesResponse, ListProfileTimesErrorBody]:
        """Lists the start times of the available aggregated profiles of a profiling group for an aggregation period
        within the specified time range.

        Args:
            profiling_group_name: The name of the profiling group.
            start_time: The start time of the time range from which to list the profiles.
            end_time: The end time of the time range from which to list the profiles.
            period: The aggregation period. This specifies the period during which an aggregation profile collects
                posted agent profiles for a profiling group. There are 3 valid values. P1D — 1 day PT1H — 1 hour PT5M —
                5 minutes
            order_by: The order (ascending or descending by start time of the profile) to use when listing profiles.
                Defaults to TIMESTAMP_DESCENDING.
            max_results: The maximum number of profile time results returned by ListProfileTimes in paginated output.
                When this parameter is used, ListProfileTimes only returns maxResults results in a single page with a
                nextToken response element. The remaining results of the initial request can be seen by sending another
                ListProfileTimes request with the returned nextToken value.
            next_token: The nextToken value returned from a previous paginated ListProfileTimes request where maxResults
                was used and the results exceeded the value of that parameter. Pagination continues from the end of the
                previous results that returned the nextToken value. This token should be treated as an opaque identifier
                that is only used to retrieve the next items in a list and not for other programmatic purposes.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/profilingGroups/{profilingGroupName}/profileTimes"),
            path_params=[param[str]("profilingGroupName", profiling_group_name)],
            query_params=[
                param[RFC3339DateTime]("startTime", start_time),
                param[RFC3339DateTime]("endTime", end_time),
                param[str]("period", period),
                param[str | None]("orderBy", order_by),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListProfileTimesResponse],
            error_mapper=list_profile_times_error_mapper,
            request_options=request_options,
        )

    async def list_profiling_groups(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        include_description: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListProfilingGroupsResponse, ListProfilingGroupsErrorBody]:
        """Returns a list of profiling groups. The profiling groups are returned as ProfilingGroupDescription objects.

        Args:
            next_token: The nextToken value returned from a previous paginated ListProfilingGroups request where
                maxResults was used and the results exceeded the value of that parameter. Pagination continues from the
                end of the previous results that returned the nextToken value. This token should be treated as an opaque
                identifier that is only used to retrieve the next items in a list and not for other programmatic
                purposes.
            max_results: The maximum number of profiling groups results returned by ListProfilingGroups in paginated
                output. When this parameter is used, ListProfilingGroups only returns maxResults results in a single
                page along with a nextToken response element. The remaining results of the initial request can be seen
                by sending another ListProfilingGroups request with the returned nextToken value.
            include_description: A Boolean value indicating whether to include a description. If true, then a list of
                ProfilingGroupDescription objects that contain detailed information about profiling groups is returned.
                If false, then a list of profiling group names is returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/profilingGroups"),
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[bool | None]("includeDescription", include_description),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListProfilingGroupsResponse],
            error_mapper=list_profiling_groups_error_mapper,
            request_options=request_options,
        )

    async def post_agent_profile(
        self,
        profiling_group_name: str,
        *,
        profile_token: str | None = None,
        body: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], PostAgentProfileErrorBody]:
        """Submits profiling data to an aggregated profile of a profiling group. To get an aggregated profile that is
        created with this profiling data, use GetProfile .

        Args:
            profiling_group_name: The name of the profiling group with the aggregated profile that receives the
                submitted profiling data.
            profile_token: Amazon CodeGuru Profiler uses this universally unique identifier (UUID) to prevent the
                accidental submission of duplicate profiling data if there are failures and retries.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/profilingGroups/{profilingGroupName}/agentProfile"),
            path_params=[param[str]("profilingGroupName", profiling_group_name)],
            query_params=[param[str | None]("profileToken", profile_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[str | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=post_agent_profile_error_mapper,
            request_options=request_options,
        )

    async def put_permission(
        self,
        profiling_group_name: str,
        action_group: str,
        *,
        body: ProfilingGroupsPolicyRequest | ProfilingGroupsPolicyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PutPermissionResponse, PutPermissionErrorBody]:
        """Adds permissions to a profiling group's resource-based policy that are provided using an action group. If a
        profiling group doesn't have a resource-based policy, one is created for it using the permissions in the action
        group and the roles and users in the principals parameter. The one supported action group that can be added is
        agentPermission which grants ConfigureAgent and PostAgent permissions. For more information, see Resource-based
        policies in CodeGuru Profiler in the Amazon CodeGuru Profiler User Guide, ConfigureAgent , and PostAgentProfile
        . The first time you call PutPermission on a profiling group, do not specify a revisionId because it doesn't
        have a resource-based policy. Subsequent calls must provide a revisionId to specify which revision of the
        resource-based policy to add the permissions to. The response contains the profiling group's JSON-formatted
        resource policy.

        Args:
            profiling_group_name: The name of the profiling group to grant access to.
            action_group: Specifies an action group that contains permissions to add to a profiling group resource. One
                action group is supported, agentPermissions, which grants permission to perform actions required by the
                profiling agent, ConfigureAgent and PostAgentProfile permissions.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/profilingGroups/{profilingGroupName}/policy/{actionGroup}"),
            path_params=[
                param[str]("profilingGroupName", profiling_group_name),
                param[str]("actionGroup", action_group),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ProfilingGroupsPolicyRequest | ProfilingGroupsPolicyRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[PutPermissionResponse],
            error_mapper=put_permission_error_mapper,
            request_options=request_options,
        )

    async def remove_notification_channel(
        self, profiling_group_name: str, channel_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[RemoveNotificationChannelResponse, RemoveNotificationChannelErrorBody]:
        """Remove one anomaly notifications channel for a profiling group.

        Args:
            profiling_group_name: The name of the profiling group we want to change notification configuration for.
            channel_id: The id of the channel that we want to stop receiving notifications.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/profilingGroups/{profilingGroupName}/notificationConfiguration/{channelId}"
            ),
            path_params=[param[str]("profilingGroupName", profiling_group_name), param[str]("channelId", channel_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[RemoveNotificationChannelResponse],
            error_mapper=remove_notification_channel_error_mapper,
            request_options=request_options,
        )

    async def remove_permission(
        self,
        profiling_group_name: str,
        action_group: str,
        revision_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RemovePermissionResponse, RemovePermissionErrorBody]:
        """Removes permissions from a profiling group's resource-based policy that are provided using an action group.
        The one supported action group that can be removed is agentPermission which grants ConfigureAgent and PostAgent
        permissions. For more information, see Resource-based policies in CodeGuru Profiler in the Amazon CodeGuru
        Profiler User Guide, ConfigureAgent , and PostAgentProfile .

        Args:
            profiling_group_name: The name of the profiling group.
            action_group: Specifies an action group that contains the permissions to remove from a profiling group's
                resource-based policy. One action group is supported, agentPermissions, which grants ConfigureAgent and
                PostAgentProfile permissions.
            revision_id: A universally unique identifier (UUID) for the revision of the resource-based policy from which
                you want to remove permissions.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/profilingGroups/{profilingGroupName}/policy/{actionGroup}"),
            path_params=[
                param[str]("profilingGroupName", profiling_group_name),
                param[str]("actionGroup", action_group),
            ],
            query_params=[param[str]("revisionId", revision_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[RemovePermissionResponse],
            error_mapper=remove_permission_error_mapper,
            request_options=request_options,
        )

    async def update_profiling_group(
        self,
        profiling_group_name: str,
        *,
        body: ProfilingGroupsRequestUpdateProfilingGroup | ProfilingGroupsRequestUpdateProfilingGroupDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateProfilingGroupResponse, UpdateProfilingGroupErrorBody]:
        """Updates a profiling group.

        Args:
            profiling_group_name: The name of the profiling group to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/profilingGroups/{profilingGroupName}"),
            path_params=[param[str]("profilingGroupName", profiling_group_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                ProfilingGroupsRequestUpdateProfilingGroup | ProfilingGroupsRequestUpdateProfilingGroupDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateProfilingGroupResponse],
            error_mapper=update_profiling_group_error_mapper,
            request_options=request_options,
        )
