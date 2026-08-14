from typing import TypedDict
from langgraph.graph import StateGraph
from langgraph.graph import END
from app.llm import llm
from app.prompts import (
    PLANNER_PROMPT,
    RESEARCH_PROMPT,
    WRITER_PROMPT,
    REVIEWER_PROMPT,
)

# -----------------------------
# Shared State
# -----------------------------

class AgentState(TypedDict):
    question: str
    plan: str
    research: str
    answer: str
    reviewed_answer: str


# -----------------------------
# Planner Agent
# -----------------------------

def planner(state: AgentState):

    prompt = PLANNER_PROMPT.format(
        question=state["question"]
    )

    response = llm.invoke(prompt)

    return {
        "plan": response.content
    }


# -----------------------------
# Research Agent
# -----------------------------

def researcher(state: AgentState):

    prompt = RESEARCH_PROMPT.format(
        plan=state["plan"]
    )

    response = llm.invoke(prompt)

    return {
        "research": response.content
    }


# -----------------------------
# Writer Agent
# -----------------------------

def writer(state: AgentState):

    prompt = WRITER_PROMPT.format(
        research=state["research"]
    )

    response = llm.invoke(prompt)

    return {
        "answer": response.content
    }


# -----------------------------
# Reviewer Agent
# -----------------------------

def reviewer(state: AgentState):

    prompt = REVIEWER_PROMPT.format(
        answer=state["answer"]
    )

    response = llm.invoke(prompt)

    return {
        "reviewed_answer": response.content
    }


# -----------------------------
# Build Graph
# -----------------------------

workflow = StateGraph(AgentState)

workflow.add_node(
    "planner",
    planner
)

workflow.add_node(
    "researcher",
    researcher
)

workflow.add_node(
    "writer",
    writer
)

workflow.add_node(
    "reviewer",
    reviewer
)

workflow.set_entry_point("planner")

workflow.add_edge(
    "planner",
    "researcher"
)

workflow.add_edge(
    "researcher",
    "writer"
)

workflow.add_edge(
    "writer",
    "reviewer"
)

workflow.add_edge(
    "reviewer",
    END
)

graph = workflow.compile()

# -----------------------------
# Public Function
# -----------------------------

def run_graph(question: str):

    result = graph.invoke(
        {
            "question": question
        }
    )

    return {
        "plan": result["plan"],
        "research": result["research"],
        "draft": result["answer"],
        "reviewed_answer": result["reviewed_answer"]
    }