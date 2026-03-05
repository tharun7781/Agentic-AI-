from typing import Dict, Any
from .base_agent import BaseAgent


class PlannerAgent(BaseAgent):

    def __init__(self):
        super().__init__("PlannerAgent", "Workflow Planner")

    async def execute(self, task: str, context: Dict[str, Any] = None):

        self.log("Planning workflow")

        return {
            "plan": [
                "query",
                "validate",
                "analysis",
                "chart",
                "pdf"
            ],
            "status": "success"
        }