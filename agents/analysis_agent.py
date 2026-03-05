from typing import Dict, Any
from .base_agent import BaseAgent
import json


class AnalysisAgent(BaseAgent):

    def __init__(self):
        super().__init__("AnalysisAgent", "Data Analyst")

    async def execute(self, task: str, context: Dict[str, Any] = None):

        results = context.get("query_results", [])

        prompt = f"""
Analyze this dataset and provide insights.

Question:
{task}

Data:
{json.dumps(results[:50], indent=2)}
"""

        analysis = await self.call_llm(prompt)

        return {
            "summary": analysis,
            "status": "success"
        }