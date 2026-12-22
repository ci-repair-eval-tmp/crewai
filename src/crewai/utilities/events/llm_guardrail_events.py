from typing import Any, Callable, Optional

from pydantic import field_validator

from crewai.utilities.events.base_events import BaseEvent


class LLMGuardrailStartedEvent(BaseEvent):
    """Event emitted when a guardrail task starts

    Attributes:
        guardrail: Description of the guardrail being evaluated. Callables are
            normalized to their source and LLMGuardrail/HallucinationGuardrail
            instances to their description.
        retry_count: The number of times the guardrail has been retried
    """

    type: str = "llm_guardrail_started"
    guardrail: str
    retry_count: int

    @field_validator("guardrail", mode="before")
    @classmethod
    def normalize_guardrail(cls, value: Any) -> str:
        from inspect import getsource

        from crewai.tasks.llm_guardrail import LLMGuardrail
        from crewai.tasks.hallucination_guardrail import HallucinationGuardrail

        if isinstance(value, (LLMGuardrail, HallucinationGuardrail)):
            return value.description.strip()
        if isinstance(value, Callable):
            return getsource(value).strip()
        return value


class LLMGuardrailCompletedEvent(BaseEvent):
    """Event emitted when a guardrail task completes"""

    type: str = "llm_guardrail_completed"
    success: bool
    result: Any
    error: Optional[str] = None
    retry_count: int
