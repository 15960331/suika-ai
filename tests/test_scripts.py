"""Properties every script under scripts/ keeps."""

from __future__ import annotations

import ast
from pathlib import Path

import pytest

SCRIPTS = sorted((Path(__file__).resolve().parents[1] / "scripts").glob("*.py"))


def _help_texts(tree: ast.Module) -> list[str]:
    """The module docstring and every string passed to argparse, i.e. what `--help` prints."""
    texts = [ast.get_docstring(tree, clean=False) or ""]
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
            if node.func.attr in ("add_argument", "ArgumentParser", "add_sampling_args"):
                for kw in node.keywords:
                    if isinstance(kw.value, ast.Constant) and isinstance(kw.value.value, str):
                        texts.append(kw.value.value)
    return texts


@pytest.mark.parametrize("path", SCRIPTS, ids=lambda p: p.name)
def test_help_prints_on_a_cp932_console(path: Path) -> None:
    # The scripts pass __doc__ to argparse, and the Japanese Windows console writes cp932: one character outside
    # it (·, ≈, ²) made `--help` die with UnicodeEncodeError instead of printing.
    tree = ast.parse(path.read_text(encoding="utf-8"))
    for text in _help_texts(tree):
        text.encode("cp932")
