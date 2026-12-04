from __future__ import annotations

import re

from conftest import RORSCHACH_DIR

SKILL = RORSCHACH_DIR / "SKILL.md"
QUESTIONS = RORSCHACH_DIR / "references" / "questions.md"
ENFORCEMENT = RORSCHACH_DIR / "references" / "enforcement.md"


def test_skill_frontmatter():
    text = SKILL.read_text(encoding="utf-8")
    assert text.startswith("---\nname: rorschach\ndescription: Use when ")
    assert "not for" in text.split("\n---\n", 1)[0]


def test_skill_links_resolve():
    refs = set(re.findall(r"references/[\w.-]+\.md", SKILL.read_text(encoding="utf-8")))
    assert refs == {"references/questions.md", "references/enforcement.md"}
    for ref in refs:
        assert (RORSCHACH_DIR / ref).is_file(), ref


def test_skill_flow_key_steps():
    text = SKILL.read_text(encoding="utf-8")
    for needle in ("DESIGN.md", "AskUserQuestion", "variants", "@google/design.md",
                   "before installing", "deliberate violation", "never commit"):
        assert needle in text, needle


def test_enforcement_separates_the_two_checks():
    text = ENFORCEMENT.read_text(encoding="utf-8")
    assert "does not read your code" in text
    for needle in ("Tailwind", "Stylelint", "SwiftUI"):
        assert needle in text, needle


def test_files_are_english_and_short():
    for path in (SKILL, QUESTIONS, ENFORCEMENT):
        text = path.read_text(encoding="utf-8")
        assert not re.search(r"[äöüÄÖÜß]", text), path.name
        assert len(text.splitlines()) <= 120, path.name


def test_rules_found_by_dry_runs():
    skill = " ".join(SKILL.read_text(encoding="utf-8").split())
    for needle in ("never approves", "assumption", "no app yet", "which folder"):
        assert needle in skill, needle
    questions = QUESTIONS.read_text(encoding="utf-8")
    assert questions.index("Motion:") < questions.index("Which variant")
    assert "exact value" in questions
    assert "warning" in ENFORCEMENT.read_text(encoding="utf-8")
