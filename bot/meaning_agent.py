import asyncio
import json
import os
from dotenv import load_dotenv

load_dotenv()

from google.adk.agents import Agent
from google.adk.models.google_llm import Gemini
from google.adk.runners import InMemoryRunner
from google.genai import types

retry_config = types.HttpRetryOptions(
    attempts=3,
    exp_base=2,
    initial_delay=1,
    http_status_codes=[429, 500, 503, 504],
)

class MeaningAgent:
    def __init__(self):
        self.agent = Agent(
            name="MeaningAgent",
            model=Gemini(
                model="gemini-2.5-flash-lite",
                retry_options=retry_config,
                api_key=os.getenv("GOOGLE_API_KEY"),
            ),
            instruction="""
Analyze the message and return ONLY valid JSON:

{
  "harassment_risk": "LOW | MEDIUM | HIGH | CRITICAL",
  "intent": "short intent",
  "reason": "why"
}
"""
        )

        self.runner = InMemoryRunner(agent=self.agent)
        print("Meaning Agent created")

    # 🔥 SYNC FUNCTION
    def analyze_meaning(self, text: str) -> dict:
        try:
            return asyncio.run(self._run(text))
        except RuntimeError:
            # for environments where loop already exists
            loop = asyncio.get_event_loop()
            return loop.run_until_complete(self._run(text))

    async def _run(self, text: str) -> dict:
        result = await self.runner.run_debug(text)
        return json.loads(result.final_output)
