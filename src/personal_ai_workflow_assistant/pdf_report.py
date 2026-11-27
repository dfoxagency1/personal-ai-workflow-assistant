"""PDF rendering from a structured Report (reportlab, optional)."""
from __future__ import annotations

from pathlib import Path

from .documents import Report


def render_pdf(report: Report, output: str | Path) -> Path:
    """Render ``report`` to PDF. Raises RuntimeError if reportlab is missing."""
    try:
        from reportlab.lib.pagesizes import A4
        from reportlab.lib.styles import getSampleStyleSheet
        from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle
        from reportlab.lib import colors
    except ImportError as exc:  # pragma: no cover
        raise RuntimeError(
            "PDF needs reportlab: pip install reportlab"
        ) from exc

    output = Path(output)
    if output.suffix.lower() != ".pdf":
        output = output.with_suffix(".pdf")
    output.parent.mkdir(parents=True, exist_ok=True)

    styles = getSampleStyleSheet()
    story = [Paragraph(report.title, styles["Title"]), Spacer(1, 12)]
    if report.summary:
        story += [Paragraph(report.summary, styles["Normal"]), Spacer(1, 12)]
    for section in report.sections:
        story.append(Paragraph(section.heading, styles["Heading2"]))
        story.append(Paragraph(section.body, styles["Normal"]))
        for bullet in section.bullets:
            story.append(Paragraph(f"• {bullet}", styles["Normal"]))
        story.append(Spacer(1, 8))
    for name, rows in report.tables.items():
        story.append(Paragraph(name, styles["Heading2"]))
        table = Table([[Paragraph(c, styles["Normal"]) for c in row] for row in rows])
        table.setStyle(TableStyle([
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
        ]))
        story += [table, Spacer(1, 12)]

    SimpleDocTemplate(str(output), pagesize=A4).build(story)
    return output
