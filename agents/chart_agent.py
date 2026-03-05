from typing import Dict, Any
from .base_agent import BaseAgent
import pandas as pd
import matplotlib.pyplot as plt
import os


class ChartAgent(BaseAgent):

    def __init__(self):
        super().__init__("ChartAgent", "Visualization Agent")

        os.makedirs("charts", exist_ok=True)

    async def execute(self, task: str, context: Dict[str, Any] = None):

        data = context.get("query_results", [])

        if not data:
            return {"status": "no_data"}

        df = pd.DataFrame(data)

        numeric_cols = df.select_dtypes(include=["int", "float"]).columns

        if len(numeric_cols) == 0:
            return {"status": "no_numeric"}

        col = numeric_cols[0]

        df[col].plot(kind="bar")

        chart_path = "charts/chart.png"

        plt.savefig(chart_path)

        plt.close()

        return {
            "chart_path": chart_path,
            "status": "success"
        }