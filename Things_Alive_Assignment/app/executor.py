"""Safe execution of already-validated actions."""
from __future__ import annotations

from typing import Any

from .models import CreateAlertRule, ListRules, QueryStatus
from .registry import DEVICES, RULES


def execute(action: CreateAlertRule | QueryStatus | ListRules) -> dict[str, Any]:
    if isinstance(action, CreateAlertRule):
        rule = action.model_dump(mode="json")
        rule["id"] = len(RULES) + 1
        RULES.append(rule)
        return {"message": "Alert rule created successfully.", "rule_id": rule["id"]}
    if isinstance(action, QueryStatus):
        return {"device_id": action.device_id, "metric": action.metric,
                "value": DEVICES[action.device_id][action.metric]}
    rules = [rule for rule in RULES if action.device_id is None or rule["device_id"] == action.device_id]
    return {"rules": rules, "count": len(rules)}
