from typing import Any, Optional

from crewai.utilities.events.base_events import BaseEvent


class LLMGuardrailStartedEvent(BaseEvent):
    """Event emitted when a guardrail task starts

    Attributes:
        guardrail: The guardrail description, normalized to a string from a
            string, callable, or LLMGuardrail/HallucinationGuardrail instance
        retry_count: The number of times the guardrail has been retried
    """

    type: str = "llm_guardrail_started"
    guardrail: str
    retry_count: int

    def __init__(self, **data):
        from inspect import getsource

        from crewai.tasks.llm_guardrail import LLMGuardrail
        from crewai.tasks.hallucination_guardrail import HallucinationGuardrail

        guardrail = data.get("guardrail")
        if isinstance(guardrail, (LLMGuardrail, HallucinationGuardrail)):
            data["guardrail"] = guardrail.description.strip()
        elif callable(guardrail):
            data["guardrail"] = getsource(guardrail).strip()

        super().__init__(**data)


class LLMGuardrailCompletedEvent(BaseEvent):
    """Event emitted when a guardrail task completes"""

    type: str = "llm_guardrail_completed"
    success: bool
    result: Any
    error: Optional[str] = None
    retry_count: int
