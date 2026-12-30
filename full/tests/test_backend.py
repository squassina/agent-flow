import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "backend"))

import pytest

from tools import tool_calculator


@pytest.mark.parametrize("expression, expected", [
    ("2 + 2 * 3", "8"),
    ("(2 + 2) * 3", "12"),
    ("-7 // 2", "-4"),
    ("2 ** 10", "1024"),
    ("10 / 4", "2.5"),
])
def test_calculator_computes(expression, expected):
    assert tool_calculator(expression) == expected


@pytest.mark.parametrize("expression", [
    "__import__('os').system('id')",
    "open('/etc/passwd')",
    "'a' * 10",
    "1 / 0",
    "2 ** 101",
    "((10 ** 100) ** 100) ** 100",
    "",
])
def test_calculator_refuses(expression):
    assert tool_calculator(expression).startswith("Erro no cálculo")


@pytest.fixture(scope="module")
def runner(tmp_path_factory):
    os.chdir(tmp_path_factory.mktemp("db"))
    os.environ["DATABASE_URL"] = "sqlite:///./test.db"
    import runner
    return runner


HISTORY = [(1, "Research", "a" * 900), (2, "Write", "draft")]


def test_chain_mode_sends_only_the_previous_output(runner):
    assert runner.build_input("chain", "request", HISTORY, "draft") == "draft"


def test_shared_mode_sends_request_and_shortens_older_steps(runner):
    text = runner.build_input("shared", "request", HISTORY, "draft")
    assert "## Original request\nrequest" in text
    assert "a" * runner.SNIPPET_CHARS + "…" in text
    assert "a" * (runner.SNIPPET_CHARS + 1) not in text
    assert text.endswith("## Previous step output\ndraft")


def test_first_step_gets_the_request_alone(runner):
    assert runner.build_input("shared", "request", [], "request") == "request"
