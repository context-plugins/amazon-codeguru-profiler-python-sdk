from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ProfilingGroupsConfigureAgentRequest(SdkBaseModel):
    fleet_instance_id: Optional[str] = Field(default=UNSET, alias="fleetInstanceId")
    """A universally unique identifier (UUID) for a profiling instance. For example, if the profiling instance is an
    Amazon EC2 instance, it is the instance ID. If it is an AWS Fargate container, it is the container's task ID."""

    metadata: Optional[dict[str, str]] = UNSET
    """Metadata captured about the compute platform the agent is running on. It includes information about sampling and
    reporting. The valid fields are: COMPUTE_PLATFORM - The compute platform on which the agent is running AGENT_ID -
    The ID for an agent instance. AWS_REQUEST_ID - The AWS request ID of a Lambda invocation. EXECUTION_ENVIRONMENT -
    The execution environment a Lambda function is running on. LAMBDA_FUNCTION_ARN - The Amazon Resource Name (ARN) that
    is used to invoke a Lambda function. LAMBDA_MEMORY_LIMIT_IN_MB - The memory allocated to a Lambda function.
    LAMBDA_REMAINING_TIME_IN_MILLISECO"""


class ProfilingGroupsConfigureAgentRequestDict(TypedDict):
    fleet_instance_id: NotRequired[str]
    metadata: NotRequired[dict[str, str]]
