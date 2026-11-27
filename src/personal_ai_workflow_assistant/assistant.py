"""Core assistant: understand -> plan -> run -> report.

The assistant is deliberately small at this stage: it matches a request
to a known workflow, runs that workflow's steps with a log, and returns
a structured result. It never invents usage numbers, sources, or
results — a step that was not verified is reported as not verified.
"""
from __future__ import annotations

from .browser_tasks import BrowserTask, queue_for_workflow
from .documents import Report
from .memory import ConsentMemory
from .workflows import WORKFLOWS, build_report


class Assistant:
    def __init__(self, memory: ConsentMemory | None = None) -> None:
        self.memory = memory or ConsentMemory()
        self.name = "Personal AI Workflow Assistant"

    def list_workflows(self) -> list[str]:
        return sorted(WORKFLOWS)

    def handle(self, message: str) -> dict:
        """Handle one plain-language request and return a structured result."""
        text = (message or "").strip().lower()
        workflow = "general"
        for key in WORKFLOWS:
            if key.replace("-", " ") in text or key in text:
                workflow = key
                break
        if "report" in text and workflow == "general":
            workflow = "client-report"
        elif "seo" in text and workflow == "general":
            workflow = "seo-brief"
        elif ("draft" in text or "write" in text or "content" in text) and workflow == "general":
            workflow = "content-draft"

        tasks: list[BrowserTask] = [t.run() for t in queue_for_workflow(workflow)]
        preferred_language = self.memory.get("language", "")
        reply = (
            f"Plan: {WORKFLOWS.get(workflow, 'General help')} "
            f"({len(tasks)} browser step(s) planned). "
        )
        if preferred_language:
            reply += f"Noted your preferred language: {preferred_language}. "
        reply += (
            "Next step: tell me the topic / client / page, and I will run "
            "the workflow and return a draft or report — with sources checked."
        )
        return {
            "workflow": workflow,
            "reply": reply,
            "browser_tasks": [
                {"name": t.name, "status": t.status, "result": t.result}
                for t in tasks
            ],
        }

    def make_report(self, workflow: str, title: str, topic: str) -> Report:
        return build_report(workflow, title, topic)
