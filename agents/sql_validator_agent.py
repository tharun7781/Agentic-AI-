from typing import Dict, Any
from .base_agent import BaseAgent


class SQLValidatorAgent(BaseAgent):

    def __init__(self):
        super().__init__("SQLValidatorAgent", "SQL Validator")

    async def execute(self, task: str, context: Dict[str, Any] = None):

        sql_query = context.get("sql_query")

        prompt = f"""
Validate this SQL query and correct it if needed:

{sql_query}

Return only valid SQL.
"""

        fixed_sql = await self.call_llm(prompt)

        return {
            "validated_sql": fixed_sql,
            "status": "success"
        }