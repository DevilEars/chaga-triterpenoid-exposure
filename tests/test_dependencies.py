"""Reminders that fail when a dependency workaround stops being needed.

These tests exist to go red. A green suite here means the workaround in the
Makefile's check target is still required.
"""

from __future__ import annotations

from importlib.metadata import version


def _tuple(raw: str) -> tuple[int, ...]:
    parts = []
    for piece in raw.split("."):
        digits = ""
        for ch in piece:
            if not ch.isdigit():
                break
            digits += ch
        if not digits:
            break
        parts.append(int(digits))
    return tuple(parts)


def test_pillow_is_older_than_the_release_that_fixes_the_ignored_cve():
    """Fails once pillow 13.1.0 or later is installed.

    When this fails, the workaround is over: remove
    `--ignore-vuln CVE-2026-137940` from the pip-audit line in the Makefile's
    check target, and delete this test file.
    """
    installed = version("pillow")
    assert _tuple(installed) < (13, 1, 0), (
        f"pillow {installed} is installed, which is 13.1.0 or later. "
        "CVE-2026-137940 is fixed there, so the workaround is no longer needed: "
        "remove '--ignore-vuln CVE-2026-137940' from the pip-audit line in the "
        "Makefile's check target, and delete tests/test_dependencies.py."
    )
