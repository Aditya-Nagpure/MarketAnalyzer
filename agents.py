from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage

load_dotenv()
llm = ChatGroq(model="llama-3.1-8b-instant", max_tokens=1024)


def research_agent(state: dict) -> dict:
    """Gathers raw market information about the topic."""
    topic = state["topic"]
    messages = [
        SystemMessage(content="You are a market research analyst. Gather key facts, market size, major players, and recent trends for the given topic. Be concise and factual."),
        HumanMessage(content=f"Research the market for: {topic}"),
    ]
    response = llm.invoke(messages)
    state["research"] = response.content
    state["logs"].append("Research Agent: Data gathered successfully.")
    return state


def analysis_agent(state: dict) -> dict:
    """Analyzes the research data for insights."""
    research = state["research"]
    messages = [
        SystemMessage(content="You are a strategic analyst. Based on the research provided, identify: 1) Key opportunities 2) Main risks 3) Competitive landscape summary. Be concise."),
        HumanMessage(content=f"Analyze this market research:\n\n{research}"),
    ]
    response = llm.invoke(messages)
    state["analysis"] = response.content
    state["logs"].append("Analysis Agent: Insights generated successfully.")
    return state


def report_agent(state: dict) -> dict:
    """Generates the final market intelligence report."""
    topic = state["topic"]
    research = state["research"]
    analysis = state["analysis"]
    messages = [
        SystemMessage(content="You are a report writer. Create a concise, structured market intelligence report with sections: Executive Summary, Market Overview, Key Insights, and Recommendation."),
        HumanMessage(content=f"Write a market report for '{topic}' using:\n\nRESEARCH:\n{research}\n\nANALYSIS:\n{analysis}"),
    ]
    response = llm.invoke(messages)
    state["report"] = response.content
    state["logs"].append("Report Agent: Final report compiled.")
    return state
