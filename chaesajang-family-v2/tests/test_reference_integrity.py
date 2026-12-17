"""Every pointer a skill gives the model must land somewhere.

Skills tell the model to read `references/x.md`, to check "persona_core.md 9절",
or to apply AP-11 / RULE-03 / P-RHYTHM-B / V-RHYTHM-C / Q-17. When a core file
is renumbered or a heading renamed, these pointers break silently: the model
reads nothing, or guesses. This test resolves each pointer against the files
the skill actually ships.
"""

import re
from pathlib import Path

import pytest
import yaml

FAMILY = Path(__file__).resolve().parents[1]
CORE = FAMILY / "chaesajang-core"


def _skill_dirs() -> list[Path]:
    registry = yaml.safe_load((FAMILY / "family.yaml").read_text(encoding="utf-8"))
    dirs = [FAMILY / entry["source"] for entry in registry["skills"]]
    dirs.append(FAMILY / "chaesajang-family-optimizer")
    return dirs


def _documents(skill: Path) -> list[Path]:
    refs = skill / "references"
    return [skill / "SKILL.md", *(sorted(refs.glob("*.md")) if refs.is_dir() else [])]


def _ids(path: Path, pattern: str) -> set[str]:
    return set(re.findall(pattern, path.read_text(encoding="utf-8"), re.M))


def _defined_ids() -> dict[str, set[str]]:
    questions: set[str] = set()
    for bank in (FAMILY / "chaesajang-advisor" / "references").glob("question_bank_*.md"):
        questions |= _ids(bank, r"^[#*\-\s|]*\**(Q-\d+)")
    return {
        "persona": _ids(CORE / "persona_core.md", r"^## (\d+)\."),
        "AP": _ids(CORE / "anti_patterns_core.md", r"^## (AP-\d+)"),
        "RULE": _ids(CORE / "transformation_core.md", r"^## (RULE-\d+)"),
        "P": _ids(CORE / "reference_core.md", r"^### (P-(?:RHYTHM|STRUCTURE)-[A-Z])"),
        "V": _ids(CORE / "reference_youtube.md", r"^### (V-RHYTHM-[A-Z])"),
        "Q": questions,
    }


CASES = [(skill, doc) for skill in _skill_dirs() for doc in _documents(skill)]
IDS = [f"{doc.parent.name if doc.name == 'SKILL.md' else doc.parent.parent.name}/{doc.name}" for _, doc in CASES]


@pytest.mark.parametrize(("skill", "doc"), CASES, ids=IDS)
def test_reference_files_exist(skill: Path, doc: Path) -> None:
    text = doc.read_text(encoding="utf-8")
    missing = [
        name
        for name in re.findall(r"references/([\w\-.]+\.md)", text)
        if not (skill / "references" / name).exists()
    ]
    # Bare mentions of family files (`persona_core.md`) must ship with the skill too.
    # Core files name media deltas conditionally ("예: 유튜브 → `anti_patterns_youtube.md`");
    # that pointer only binds skills that ship a delta for that medium.
    ships_youtube = any((skill / "references").glob("*_youtube.md"))
    missing += [
        name
        for name in re.findall(r"`([\w\-]+_(?:core|youtube)\.md)`", text)
        if not (skill / "references" / name).exists()
        and not (skill / name).exists()
        and (ships_youtube or not name.endswith("_youtube.md"))
    ]
    assert not missing, f"{doc}: points to files the skill does not ship: {sorted(set(missing))}"


@pytest.mark.parametrize(("skill", "doc"), CASES, ids=IDS)
def test_section_and_rule_ids_resolve(skill: Path, doc: Path) -> None:
    text = doc.read_text(encoding="utf-8")
    defined = _defined_ids()
    unresolved = []
    for match in re.finditer(r"persona_core(?:\.md)?`?\s*(\d+)(?:·(\d+))?절", text):
        unresolved += [g for g in match.groups() if g and g not in defined["persona"]]
    for match in re.finditer(r"코어\s*(\d+)절", text):
        if match.group(1) not in defined["persona"]:
            unresolved.append(f"코어 {match.group(1)}절")
    for kind, pattern in [
        ("AP", r"\b(AP-\d+)\b"),
        ("RULE", r"\b(RULE-\d+)\b"),
        ("P", r"\b(P-(?:RHYTHM|STRUCTURE)-[A-Z])\b"),
        ("V", r"\b(V-RHYTHM-[A-Z])\b"),
        ("Q", r"\b(Q-\d+)\b"),
    ]:
        unresolved += [i for i in re.findall(pattern, text) if i not in defined[kind]]
    # Ranges such as "AP-01~11" name their ends; both ends must exist.
    for match in re.finditer(r"\bAP-(\d+)~(\d+)", text):
        unresolved += [f"AP-{n}" for n in match.groups() if f"AP-{n}" not in defined["AP"]]
    assert not unresolved, f"{doc}: unresolved ids {sorted(set(unresolved))}"


@pytest.mark.parametrize(("skill", "doc"), CASES, ids=IDS)
def test_quoted_section_titles_exist(skill: Path, doc: Path) -> None:
    """`template_core.md`의 "예상치 못한 연결" must name a heading or bold label in that file."""
    text = doc.read_text(encoding="utf-8")
    broken = []
    for name, title in re.findall(r"`(?:references/)?([\w\-]+\.md)`의\s*\"([^\"]+)\"", text):
        target = skill / "references" / name
        if not target.exists():
            target = CORE / name
        body = target.read_text(encoding="utf-8")
        labels = re.findall(r"^#+ (.*)$", body, re.M) + re.findall(r"\*\*([^*]+)\*\*", body)
        if not any(title in label for label in labels):
            broken.append(f'{name} "{title}"')
    assert not broken, f"{doc}: quoted titles not found: {broken}"
