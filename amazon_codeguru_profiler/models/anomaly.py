from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .anomaly_instance import AnomalyInstance, AnomalyInstanceDict
from .metric import Metric, MetricDict


class Anomaly(SdkBaseModel):
    metric: Metric
    reason: str
    """The reason for which metric was flagged as anomalous."""

    instances: list[AnomalyInstance]
    """A list of the instances of the detected anomalies during the requested period."""


class AnomalyDict(TypedDict):
    metric: MetricDict
    reason: str
    instances: list[AnomalyInstanceDict]
