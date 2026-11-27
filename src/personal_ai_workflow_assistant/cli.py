"""Command-line interface: chat, report, workflows."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .assistant import Assistant
from .memory import ConsentMemory


def _assistant() -> Assistant:
    return Assistant(ConsentMemory())


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="personal-ai-workflow-assistant",
        description="AI-powered personal assistant and workflow automation (alpha).",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    chat = sub.add_parser("chat", help="Handle one plain-language request.")
    chat.add_argument("--message", required=True)

    rep = sub.add_parser("report", help="Build a structured report (Markdown + PDF).")
    rep.add_argument("--title", required=True)
    rep.add_argument("--topic", default="Dfox Agency client work")
    rep.add_argument("--workflow", default="client-report",
                     choices=["client-report", "seo-brief", "content-draft", "outreach-follow-up"])
    rep.add_argument("--output", default="out/report")

    sub.add_parser("workflows", help="List available workflows.")
    mem = sub.add_parser("memory", help="Consent-first memory: show, consent, or clear.")
    mem.add_argument("action", choices=["show", "consent", "clear"])

    args = parser.parse_args(argv)
    assistant = _assistant()

    if args.command == "chat":
        result = assistant.handle(args.message)
        print(result["reply"])
        for task in result["browser_tasks"]:
            print(f"  - {task['name']}: {task['status']} — {task['result']}")
        return 0

    if args.command == "workflows":
        for name in assistant.list_workflows():
            from .workflows import WORKFLOWS
            print(f"{name}: {WORKFLOWS[name]}")
        return 0

    if args.command == "memory":
        if args.action == "consent":
            assistant.memory.give_consent()
            print("Consent recorded locally. Preferences can now be stored.")
        elif args.action == "clear":
            assistant.memory.clear()
            print("Memory cleared.")
        else:
            print(assistant.memory.export())
        return 0

    if args.command == "report":
        report = assistant.make_report(args.workflow, args.title, args.topic)
        out = Path(args.output)
        out.parent.mkdir(parents=True, exist_ok=True)
        md_path = out.with_suffix(".md")
        md_path.write_text(report.to_markdown(), encoding="utf-8")
        print(f"Markdown: {md_path}")
        try:
            from .pdf_report import render_pdf
            pdf_path = render_pdf(report, out.with_suffix(".pdf"))
            print(f"PDF: {pdf_path}")
        except RuntimeError as exc:
            print(f"PDF skipped: {exc}")
        return 0

    parser.print_help()
    return 1


if __name__ == "__main__":
    sys.exit(main())
