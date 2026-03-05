import sqlite3
from typing import Dict, Any, List
from .base_agent import BaseAgent

class QueryAgent(BaseAgent):

    def __init__(self, db_path="retail_banking.db"):

        super().__init__("QueryAgent", "Database Query Specialist")

        self.db_path = db_path

    async def execute(self, task: str, context: Dict[str, Any] = None):

        self.log(f"Processing query: {task}")

        sql_query = await self.generate_sql(task)

        results = self.run_query(sql_query)

        return {
            "sql_query": sql_query,
            "results": results,
            "row_count": len(results),
            "status": "success"
        }

    async def generate_sql(self, question):

        prompt = f"""
You are a SQL expert.

Convert the following question into SQLite SQL.

Question:
{question}

Return ONLY SQL query.
"""

        sql = await self.call_llm(prompt)

        return sql.strip()

    def run_query(self, sql):

        conn = sqlite3.connect(self.db_path)

        conn.row_factory = sqlite3.Row

        cursor = conn.cursor()

        try:

            cursor.execute(sql)

            rows = cursor.fetchall()

            return [dict(row) for row in rows]

        except Exception as e:

            return [{"error": str(e)}]

        finally:

            conn.close()