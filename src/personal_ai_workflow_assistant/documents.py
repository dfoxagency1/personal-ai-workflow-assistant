"""Structured documents: data first, rendering second.

A ``Report`` is plain data (title, sections, tables). Markdown and PDF
are rendered from the same object, so the two outputs cannot drift apart.
"""
from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class Section:
    heading: str
    body: str
    bullets: list[str] = field(default_factory=list)


@dataclass
class Report:
    title: str
    summary: str = ""
    sections: list[Section] = field(default_factory=list)
    tables: dict[str, list[list[str]]] = field(default_factory=dict)

    def add_section(self, heading: str, body: str, bullets: list[str] | None = None) -> None:
        self.sections.append(Section(heading, body, bullets or []))

    def add_table(self, name: str, rows: list[list[str]]) -> None:
        self.tables[name] = rows

    def to_markdown(self) -> str:
        lines = [f"# {self.title}", ""]
        if self.summary:
            lines += [self.summary, ""]
        for s in self.sections:
            lines += [f"## {s.heading}", "", s.body, ""]
            for b in s.bullets:
                lines.append(f"- {b}")
            if s.bullets:
                lines.append("")
        for name, rows in self.tables.items():
            lines += [f"## {name}", ""]
            for row in rows:
                lines.append(" | ".join(row))
            lines.append("")
        return "\n".join(lines).strip() + "\n"
