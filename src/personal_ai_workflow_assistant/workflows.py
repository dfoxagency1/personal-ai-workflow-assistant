"""Ready-made workflows — Dfox Agency first.

Each workflow is a named, repeatable shape of work: what it produces,
which steps it needs, and what counts as done. Adding a workflow means
adding one entry here plus its browser steps in browser_tasks.py.
"""
from __future__ import annotations

from .documents import Report

WORKFLOWS = {
    "content-draft": "Content draft — outline + draft for a client page or article.",
    "seo-brief": "SEO brief — keyword and structure brief for a page.",
    "client-report": "Client report — structured report + PDF for a client.",
    "outreach-follow-up": "Outreach follow-up — follow-up draft from a short note.",
    "general": "General help — plan the request and ask one clarifying question.",
}


def build_report(workflow: str, title: str, topic: str) -> Report:
    """Build the starter structured report for a workflow + topic."""
    report = Report(
        title=title,
        summary=f"{WORKFLOWS.get(workflow, 'General help')} — topic: {topic}.",
    )
    if workflow == "client-report":
        report.add_section(
            "What was done",
            f"Work completed for {topic}, with each item traced to its source.",
            bullets=["Scope agreed", "Work executed step by step", "Results checked"],
        )
        report.add_section(
            "Results",
            "Results go here once the workflow runs — no numbers are invented.",
        )
        report.add_table("Summary", [["Item", "Status"], ["Scope", "Agreed"], ["Delivery", "This report"]])
    elif workflow == "seo-brief":
        report.add_section(
            "Page goal",
            f"Rank and serve readers for {topic}: one clear topic, one clear audience.",
        )
        report.add_section(
            "Structure",
            "H1, then H2 sections in reading order, each answering one question.",
            bullets=["H1: main topic", "H2: what it is", "H2: how it works / what to check", "H2: next step"],
        )
        report.add_table("Checks", [["Check", "Status"], ["Title + H1", "To do"], ["Sources", "To do"]])
    elif workflow == "content-draft":
        report.add_section("Outline", f"Draft outline for {topic}.", bullets=["Intro — one paragraph", "Main points — short sections", "Next step — one clear action"])
        report.add_section("Draft", "Draft text is written here after research, with sources noted.")
    elif workflow == "outreach-follow-up":
        report.add_section("Follow-up", f"Short, specific follow-up about {topic}.", bullets=["Remind — one line on the last message", "Value — one useful point", "Ask — one clear next step"])
    else:
        report.add_section("Plan", f"Plan for: {topic}.", bullets=["Clarify the goal", "Run the matching workflow", "Return a checked result"])
    return report
