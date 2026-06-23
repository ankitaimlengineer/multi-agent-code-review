from langgraph.graph import StateGraph
from typing import TypedDict
from agents import run_agent
from prompts import *

# ---------------- STATE ----------------

class State(TypedDict):
    code: str
    analysis: str
    bugs: str
    security: str
    optimization: str
    testcases: str
    quality: str
    suggestions: str
    report: str


# ---------------- NODES ----------------

def analyzer_node(state: State):
    state["analysis"] = run_agent(
        ANALYZER_PROMPT.format(code=state["code"])
    )
    return state


def bug_node(state: State):
    state["bugs"] = run_agent(
        BUG_DETECTOR_PROMPT.format(code=state["code"])
    )
    return state


def security_node(state: State):
    state["security"] = run_agent(
        SECURITY_PROMPT.format(code=state["code"])
    )
    return state


def optimization_node(state: State):
    state["optimization"] = run_agent(
        OPTIMIZATION_PROMPT.format(code=state["code"])
    )
    return state


def quality_node(state: State):
    state["quality"] = run_agent(
        QUALITY_PROMPT.format(code=state["code"])
    )
    return state


def testcase_node(state: State):
    state["testcases"] = run_agent(
        TESTCASE_PROMPT.format(code=state["code"])
    )
    return state


def suggestion_node(state: State):
    state["suggestions"] = run_agent(
        SUGGESTION_PROMPT.format(
            analysis=state["analysis"],
            bugs=state["bugs"],
            security=state["security"],
            optimization=state["optimization"],
            quality=state["quality"]
        )
    )
    return state


def summary_node(state: State):
    state["report"] = run_agent(
        SUMMARY_PROMPT.format(
            analysis=state["analysis"],
            bugs=state["bugs"],
            security=state["security"],
            optimization=state["optimization"],
            quality=state["quality"],
            testcases=state["testcases"],
            suggestions=state["suggestions"]
        )
    )
    return state


# ---------------- WORKFLOW ----------------

workflow = StateGraph(State)

workflow.add_node("analyzer", analyzer_node)
workflow.add_node("bugs", bug_node)
workflow.add_node("security", security_node)
workflow.add_node("optimization", optimization_node)
workflow.add_node("quality", quality_node)
workflow.add_node("testcases", testcase_node)
workflow.add_node("suggestion", suggestion_node)
workflow.add_node("summary", summary_node)

workflow.set_entry_point("analyzer")

workflow.add_edge("analyzer", "bugs")
workflow.add_edge("bugs", "security")
workflow.add_edge("security", "optimization")
workflow.add_edge("optimization", "quality")
workflow.add_edge("quality", "testcases")
workflow.add_edge("testcases", "suggestion")
workflow.add_edge("suggestion", "summary")

workflow.set_finish_point("summary")

app = workflow.compile()


# ---------------- RUN FUNCTION ----------------

def run_graph(code: str):
    return app.invoke({
        "code": code,
        "analysis": "",
        "bugs": "",
        "security": "",
        "optimization": "",
        "quality": "",
        "testcases": "",
        "suggestions": "",
        "report": ""
    })