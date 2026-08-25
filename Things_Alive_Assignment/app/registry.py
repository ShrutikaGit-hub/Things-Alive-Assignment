"""Static mock facility registry and intentionally ephemeral rule storage."""
from typing import Any

DEVICES: dict[str, dict[str, Any]] = {
    "warehouse-3": {"temperature": 38.5, "humidity": 62},
    "cold-storage-1": {"temperature": 4.2, "humidity": 71},
    "server-room-1": {"temperature": 22.5, "humidity": 45},
    "front-gate-camera": {"status": "online"},
    "office-floor-1": {"temperature": 24.1, "humidity": 50},
    "reactor-room-1": {"temperature": 85.0, "pressure": 4500},
}

RULES: list[dict[str, Any]] = []


def clear_rules() -> None:
    """Reset state; used by test fixtures only."""
    RULES.clear()
