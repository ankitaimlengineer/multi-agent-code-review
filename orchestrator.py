from agents import run_agent
from prompts import *

def run_workflow(code):

    analysis = run_agent(ANALYZER_PROMPT.format(code=code))
    bugs = run_agent(BUG_DETECTOR_PROMPT.format(code=code))
    suggestions = run_agent(SUGGESTION_PROMPT.format(
        analysis=analysis,
        bugs=bugs
    ))

    final_report = run_agent(SUMMARY_PROMPT.format(
        analysis=analysis,
        bugs=bugs,
        suggestions=suggestions
    ))

    return {
        "analysis": analysis,
        "bugs": bugs,
        "suggestions": suggestions,
        "report": final_report
    }