from langgraph.graph import StateGraph, END
from typing import TypedDict

from .planner_agent import PlannerAgent
from .query_agent import QueryAgent
from .sql_validator_agent import SQLValidatorAgent
from .analysis_agent import AnalysisAgent
from .chart_agent import ChartAgent
from .pdf_agent import PDFAgent


class AgentState(TypedDict):

    question: str
    sql_query: str
    query_results: list
    summary: str
    chart_path: str
    pdf_path: str


planner = PlannerAgent()
query = QueryAgent()
validator = SQLValidatorAgent()
analysis = AnalysisAgent()
chart = ChartAgent()
pdf = PDFAgent()


async def planner_node(state):
    await planner.execute(state["question"])
    return state


async def query_node(state):
    result = await query.execute(state["question"])
    state["sql_query"] = result["sql_query"]
    state["query_results"] = result["results"]
    return state


async def validator_node(state):
    result = await validator.execute(state["question"], {"sql_query": state["sql_query"]})
    state["sql_query"] = result["validated_sql"]
    return state


async def analysis_node(state):
    result = await analysis.execute(state["question"], {"query_results": state["query_results"]})
    state["summary"] = result["summary"]
    return state


async def chart_node(state):
    result = await chart.execute(state["question"], {"query_results": state["query_results"]})
    state["chart_path"] = result.get("chart_path")
    return state


async def pdf_node(state):
    result = await pdf.execute(state["question"], {
        "summary": state["summary"],
        "chart_path": state["chart_path"]
    })
    state["pdf_path"] = result["pdf_path"]
    return state


def build_graph():

    builder = StateGraph(AgentState)

    builder.add_node("planner", planner_node)
    builder.add_node("query", query_node)
    builder.add_node("validator", validator_node)
    builder.add_node("analysis", analysis_node)
    builder.add_node("chart", chart_node)
    builder.add_node("pdf", pdf_node)

    builder.set_entry_point("planner")

    builder.add_edge("planner", "query")
    builder.add_edge("query", "validator")
    builder.add_edge("validator", "analysis")
    builder.add_edge("analysis", "chart")
    builder.add_edge("chart", "pdf")
    builder.add_edge("pdf", END)

    return builder.compile()