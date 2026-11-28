"""The testing guide's harness snippet runs against the code."""

from __future__ import annotations

import inspect
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
FENCE = re.compile(r"^```python\n(.*?)^```", re.DOTALL | re.MULTILINE)


def _section(text: str, heading: str) -> str:
    start = text.index(f"## {heading}\n")
    rest = text[start + 1 :]
    match = re.search(r"^## ", rest, re.MULTILINE)
    return rest[: match.start()] if match else rest


async def test_testing_snippet_runs(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(ROOT)
    section = _section((ROOT / "docs" / "testing-plugins.md").read_text(), "The harness")
    blocks = FENCE.findall(section)
    assert blocks, "The harness section has no python block"
    namespace: dict[str, object] = {}
    exec(compile(blocks[0], "testing-plugins.md[The harness]", "exec"), namespace)  # noqa: S102
    tests = [v for k, v in namespace.items() if k.startswith("test_") and callable(v)]
    assert tests, "the snippet defines no test_ function"
    for fn in tests:
        outcome = fn()
        if inspect.isawaitable(outcome):
            await outcome
