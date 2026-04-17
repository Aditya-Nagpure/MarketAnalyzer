from langgraph.graph import StateGraph, END
from typing import TypedDict
from agents import research_agent, analysis_agent, report_agent


# --- State Schema ---
# This is the shared memory that flows between all agents.
# Each agent reads from it and writes its output back to it.
class MarketState(TypedDict):
    topic: str
    research: str
    analysis: str
    report: str
    logs: list[str]


def build_graph() -> StateGraph:
    graph = StateGraph(MarketState)

    # Register each agent as a node
    graph.add_node("research", research_agent)
    graph.add_node("analysis", analysis_agent)
    graph.add_node("report", report_agent)

    # Define the sequential execution order
    graph.set_entry_point("research")
    graph.add_edge("research", "analysis")
    graph.add_edge("analysis", "report")
    graph.add_edge("report", END)

    return graph.compile()


# Compiled graph instance reused across requests
app_graph = build_graph()
