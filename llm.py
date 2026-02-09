# llm.py
import os
from openai import OpenAI


class _OpenRouterLLM:
    def __init__(self):
        api_key = os.getenv("OPENROUTER_API_KEY")
        if not api_key:
            raise RuntimeError("OPENROUTER_API_KEY not set")

        self.client = OpenAI(
            base_url="https://openrouter.ai/api/v1",
            api_key=api_key,
        )
        self.model = "arcee-ai/trinity-large-preview:free"

    def invoke(self, messages):
        response = self.client.chat.completions.create(
            model=self.model,
            messages=messages,
            temperature=0.2,
            max_tokens=800,
        )
        return response.choices[0].message.content


# MUST be at top-level
llm = _OpenRouterLLM()
