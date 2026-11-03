"""Offline ověření hledání a celého protokolu nástroje pomocí falešného API."""
import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock

from main import answer_question
from search import TranscriptSearch


def response(*calls, text=""):
    return SimpleNamespace(output=list(calls), output_text=text)


def tool(query, call_id="call_1"):
    return SimpleNamespace(type="function_call", name="search_transcripts",
                           arguments=json.dumps({"query": query}), call_id=call_id)


class AssistantTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.folder = Path(self.temp.name)
        (self.folder / "lekce-01-prepis.md").write_text(
            "# Lekce 1\n\nNástroje umožňují modelu používat kalkulačku.\n", encoding="utf-8")
        (self.folder / "lekce-02-prepis.md").write_text(
            "# Lekce 2\n\nDatabáze a vyhledávání.\n", encoding="utf-8")
        (self.folder / "ignored.txt").write_text("tajneheslo", encoding="utf-8")
        (self.folder / "subfolder").mkdir()
        (self.folder / "subfolder" / "ignored.md").write_text("tajneheslo", encoding="utf-8")
        self.search = TranscriptSearch(self.folder)

    def test_accent_case_and_source_lines(self):
        result = self.search.search("NASTROJE kalkulacku")["results"]
        self.assertEqual(result[0]["file"], "lekce-01-prepis.md")
        self.assertEqual((result[0]["start_line"], result[0]["end_line"]), (1, 3))
        lines = (self.folder / result[0]["file"]).read_text(encoding="utf-8").splitlines()
        self.assertEqual(result[0]["text"], "\n".join(lines))

    def test_missing_and_ignored_files(self):
        self.assertEqual(self.search.search("tajneheslo")["results"], [])
        self.assertEqual(self.search.search("astronaut")["results"], [])
        with self.assertRaises(ValueError):
            self.search.search(42)

    def test_lesson_filter(self):
        self.assertTrue(self.search.search("lekce-01 kalkulačku")["results"])
        self.assertEqual(self.search.search("lekce-02 kalkulačku")["results"], [])
        self.assertEqual(self.search.search("lekce-01 astronaut")["results"], [])

    def test_empty_folder(self):
        with self.assertRaises(ValueError):
            TranscriptSearch(self.folder / "subfolder" / "missing")
        with tempfile.TemporaryDirectory() as empty:
            with self.assertRaises(ValueError):
                TranscriptSearch(Path(empty))

    def test_tool_result_returned_to_model(self):
        captured = []
        def create(**kwargs):
            # Zachytíme stav při každém volání, nikoli později změněný seznam.
            captured.append(dict(kwargs, input=list(kwargs["input"])))
            return response(tool("kalkulacku")) if len(captured) == 1 else response(text="Doložená odpověď")
        client = SimpleNamespace(responses=SimpleNamespace(create=create))
        answer = answer_question(client, self.search, "Co umí nástroje?", "test-model")
        self.assertEqual(answer, "Doložená odpověď")
        self.assertEqual(captured[0]["tool_choice"]["name"], "search_transcripts")
        output = captured[1]["input"][-1]
        self.assertEqual(output["type"], "function_call_output")
        self.assertEqual(output["call_id"], "call_1")
        self.assertEqual(json.loads(output["output"])["results"][0]["file"], "lekce-01-prepis.md")
        self.assertEqual(captured[1]["input"][-2].type, "function_call")

    def test_budget_forces_final_answer(self):
        captured = []
        def create(**kwargs):
            captured.append(kwargs["tool_choice"])
            return response(tool("databaze")) if len(captured) == 1 else response(text="Hotovo")
        client = SimpleNamespace(responses=SimpleNamespace(create=create))
        answer_question(client, self.search, "Dotaz", "test", max_calls=1)
        self.assertEqual(captured[-1], "none")

    def test_invalid_arguments_return_error_to_model(self):
        bad = tool("x")
        bad.arguments = "not json"
        client = SimpleNamespace(responses=SimpleNamespace(create=Mock(side_effect=[
            response(bad), response(text="Nelze odpovědět") ])))
        answer_question(client, self.search, "Dotaz", "test")
        history = client.responses.create.call_args.kwargs["input"]
        self.assertIn("error", json.loads(history[-1]["output"]))

    def test_empty_final_response_is_error(self):
        client = SimpleNamespace(responses=SimpleNamespace(create=Mock(side_effect=[
            response(tool("kalkulacku")), response()])))
        with self.assertRaises(RuntimeError):
            answer_question(client, self.search, "Dotaz", "test")


if __name__ == "__main__":
    unittest.main()
