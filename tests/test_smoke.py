from personal_ai_workflow_assistant.assistant import Assistant
from personal_ai_workflow_assistant.memory import ConsentMemory


def test_handle_routes_to_report_workflow():
    result = Assistant(ConsentMemory(path="data/test-memory.json")).handle(
        "Help me plan a client report for Dfox Agency"
    )
    assert result["workflow"] == "client-report"
    assert result["reply"]


def test_memory_needs_consent(tmp_path):
    memory = ConsentMemory(path=tmp_path / "memory.json")
    assert memory.set("language", "Roman Urdu") is False
    memory.give_consent()
    assert memory.set("language", "Roman Urdu") is True
    assert memory.get("language") == "Roman Urdu"


def test_report_renders_markdown():
    assistant = Assistant(ConsentMemory(path="data/test-memory.json"))
    report = assistant.make_report("seo-brief", "Test Brief", "labiaplasty in Islamabad")
    md = report.to_markdown()
    assert "# Test Brief" in md
    assert "labiaplasty in Islamabad" in md
