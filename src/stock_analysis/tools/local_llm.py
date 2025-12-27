from crewai.llms.base_llm import BaseLLM
from typing import Any


class LocalEchoLLM(BaseLLM):
    """A tiny local LLM-like implementation for offline testing.

    It simply echoes prompts or returns a canned response so the crew can
    initialize without requiring external provider credentials.
    """

    def __init__(self, model: str = "local-echo", **kwargs: Any):
        super().__init__(model=model, **kwargs)

    def call(self, messages, **kwargs) -> str:
        if isinstance(messages, list):
            # Join message contents for a simple response
            content = "\n".join([m.get("content", "") if isinstance(m, dict) else str(m) for m in messages])
        else:
            content = str(messages)

        return f"[LocalEchoLLM response] {content[:1000]}"

    async def acall(self, messages, **kwargs) -> str:
        return self.call(messages, **kwargs)
