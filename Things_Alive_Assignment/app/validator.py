"""Application-owned validation for actions produced by a parser."""
from __future__ import annotations

from typing import Any

from pydantic import TypeAdapter, ValidationError

from .models import Action, CreateAlertRule, ListRules, QueryStatus, Unsupported
from .registry import DEVICES

action_adapter = TypeAdapter(Action)


class CommandValidationError(Exception):
    def __init__(self, code: str, message: str, status_code: int = 422) -> None:
        self.code = code
        self.message = message
        self.status_code = status_code
        super().__init__(message)


def validate_action(raw_action: Any) -> Action:
    """Validate shape first, then validate references against the registry."""
    try:
        action = action_adapter.validate_python(raw_action)
    except ValidationError as exc:
        raise CommandValidationError("INVALID_ACTION", "Parser returned an invalid action.") from exc

    if isinstance(action, Unsupported):
        return action
    if isinstance(action, ListRules) and action.device_id is None:
        return action

    device_id = action.device_id
    if device_id not in DEVICES:
        raise CommandValidationError(
            "UNKNOWN_DEVICE", f"Device '{device_id}' does not exist in the device registry."
        )

    if isinstance(action, (CreateAlertRule, QueryStatus)):
        metric_value = DEVICES[device_id].get(action.metric)
        if metric_value is None:
            raise CommandValidationError(
                "UNKNOWN_METRIC", f"Metric '{action.metric}' is not available on device '{device_id}'."
            )
        if isinstance(action, CreateAlertRule) and not isinstance(metric_value, (int, float)):
            raise CommandValidationError(
                "INVALID_METRIC", f"Metric '{action.metric}' on '{device_id}' is not numeric and cannot be alerted on."
            )
    return action
