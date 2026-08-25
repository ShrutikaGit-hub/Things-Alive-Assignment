"""Request and structured-action models."""
from __future__ import annotations

from enum import Enum
from typing import Annotated, Literal, Union

from pydantic import BaseModel, ConfigDict, Field, field_validator


class CommandRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    text: str = Field(min_length=1, max_length=2_000)

    @field_validator("text")
    @classmethod
    def non_blank_text(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("text must not be empty")
        return value


class NotificationChannel(str, Enum):
    EMAIL = "EMAIL"
    SMS = "SMS"
    PUSH = "PUSH"


class Condition(str, Enum):
    ABOVE = "ABOVE"
    BELOW = "BELOW"
    EQUALS = "EQUALS"


class CreateAlertRule(BaseModel):
    model_config = ConfigDict(extra="forbid")
    type: Literal["CREATE_ALERT_RULE"]
    device_id: str = Field(min_length=1)
    metric: str = Field(min_length=1)
    condition: Condition
    threshold: float
    duration_minutes: float = Field(gt=0)
    notify_via: list[NotificationChannel] = Field(min_length=1)


class QueryStatus(BaseModel):
    model_config = ConfigDict(extra="forbid")
    type: Literal["QUERY_STATUS"]
    device_id: str = Field(min_length=1)
    metric: str = Field(min_length=1)


class ListRules(BaseModel):
    model_config = ConfigDict(extra="forbid")
    type: Literal["LIST_RULES"]
    device_id: str | None = None


class Unsupported(BaseModel):
    model_config = ConfigDict(extra="forbid")
    type: Literal["UNSUPPORTED"]
    reason: str = Field(min_length=1)


Action = Annotated[
    Union[CreateAlertRule, QueryStatus, ListRules, Unsupported], Field(discriminator="type")
]
