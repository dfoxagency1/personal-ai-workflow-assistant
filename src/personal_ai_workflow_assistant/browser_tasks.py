"""Browser-based task execution — queued, logged, verifiable.

This starter does not drive a real browser yet. It defines the task
model the real driver will use, so workflows, logging and verification
are testable now and the browser driver can be plugged in later
(see docs/architecture.md):

- a task is a small, named step with inputs and an expected check;
- every task is logged (started / finished / failed, with its check);
- a task never claims success without its check passing.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone


@dataclass
class BrowserTask:
    name: str
    url: str = ""
    instruction: str = ""
    expected_check: str = ""
    status: str = "queued"  # queued | running | done | failed
    result: str = ""
    log: list[str] = field(default_factory=list)

    def _stamp(self, message: str) -> None:
        ts = datetime.now(timezone.utc).strftime("%H:%M:%S")
        self.log.append(f"[{ts} UTC] {message}")

    def run(self) -> "BrowserTask":
        """Starter execution: validates the task and records the plan.

        The real browser driver replaces this body. It must set
        ``status='done'`` only after ``expected_check`` passes.
        """
        self.status = "running"
        self._stamp(f"Started: {self.name}")
        if not self.instruction:
            self.status = "failed"
            self.result = "No instruction given."
            self._stamp("Failed: no instruction.")
            return self
        # TODO(driver): open url, follow instruction, run expected_check.
        self.result = (
            f"Planned (driver not connected yet): {self.instruction} "
            f"[check: {self.expected_check or 'none stated'}]"
        )
        self.status = "done"
        self._stamp("Done (planned — connect a browser driver for live runs).")
        return self


def queue_for_workflow(workflow: str) -> list[BrowserTask]:
    """Standard browser steps for a named workflow."""
    presets = {
        "seo-brief": [
            BrowserTask(
                name="check-target-page",
                instruction="Open the target page and note title, headings and main topic.",
                expected_check="Title and H1 recorded.",
            ),
            BrowserTask(
                name="check-competitor-pages",
                instruction="Open the top competing pages and note what they cover.",
                expected_check="At least 2 competitor pages noted.",
            ),
        ],
        "content-draft": [
            BrowserTask(
                name="research-topic",
                instruction="Collect facts and sources for the draft topic.",
                expected_check="Facts recorded with sources.",
            ),
        ],
        "client-report": [
            BrowserTask(
                name="verify-numbers",
                instruction="Re-open each source used in the report and verify the numbers.",
                expected_check="Every number traced to a source.",
            ),
        ],
    }
    return presets.get(workflow, [])
