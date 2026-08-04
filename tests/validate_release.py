#!/usr/bin/env python3
"""Validate Resume Forge structure, privacy boundaries, and DOCX assets."""

from pathlib import Path
from zipfile import BadZipFile, ZipFile


ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / "resume-forge"
TEMPLATE_DIR = SKILL_DIR / "assets" / "resume-templates"

TEMPLATES = {
    "classic-ats-one-page.docx",
    "timeline-date-rail-one-page.docx",
    "research-ai-one-page.docx",
    "product-projects-one-page.docx",
    "modern-sidebar-two-column.docx",
    "senior-engineer-two-page.docx",
}

REQUIRED = {
    "SKILL.md",
    "agents/openai.yaml",
    "references/standard-workflow.md",
    "references/evidence-and-intake.md",
    "references/selection-and-layout.md",
    "references/engineering-bullets.md",
    "references/template-selection.md",
    "references/layout-style-system.md",
    "references/application-writing.md",
    "scripts/build_resume_templates.py",
    "assets/candidate-workspace-template/candidate-profile.md",
    "assets/candidate-workspace-template/claim-ledger.md",
    "assets/candidate-workspace-template/experience-library.md",
}

BANNED_TEXT = {
    "evidence-backed-tech-resume",
    "/Users/",
    "yitianwu",
    "个人资料",
    "简历工作区",
}

TEXT_SUFFIXES = {".md", ".py", ".yaml", ".yml", ".txt"}


def fail(message: str) -> None:
    raise SystemExit(f"ERROR: {message}")


def validate_structure() -> None:
    missing = sorted(path for path in REQUIRED if not (SKILL_DIR / path).is_file())
    if missing:
        fail(f"missing required files: {', '.join(missing)}")

    actual_templates = {path.name for path in TEMPLATE_DIR.glob("*.docx")}
    if actual_templates != TEMPLATES:
        fail(f"template set mismatch: {sorted(actual_templates ^ TEMPLATES)}")

    skill = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
    if not skill.startswith("---\nname: resume-forge\n"):
        fail("SKILL.md frontmatter name must be resume-forge")
    if "description:" not in skill.split("---", 2)[1]:
        fail("SKILL.md frontmatter description is missing")

    interface = (SKILL_DIR / "agents" / "openai.yaml").read_text(encoding="utf-8")
    if 'display_name: "Resume Forge"' not in interface:
        fail("agents/openai.yaml display name is stale")
    if "$resume-forge" not in interface:
        fail("agents/openai.yaml default prompt is stale")


def validate_text_privacy() -> None:
    for path in ROOT.rglob("*"):
        if not path.is_file() or ".git" in path.parts or path.suffix not in TEXT_SUFFIXES:
            continue
        if path.resolve() == Path(__file__).resolve():
            continue
        text = path.read_text(encoding="utf-8")
        for marker in BANNED_TEXT:
            if marker.lower() in text.lower():
                fail(f"banned marker {marker!r} found in {path.relative_to(ROOT)}")


def validate_docx() -> None:
    forbidden_parts = ("vbaProject", "embeddings/", "oleObject", "externalLinks/")
    for path in sorted(TEMPLATE_DIR.glob("*.docx")):
        try:
            with ZipFile(path) as archive:
                bad_member = next(
                    (name for name in archive.namelist() if any(part in name for part in forbidden_parts)),
                    None,
                )
                if bad_member:
                    fail(f"unsafe embedded part in {path.name}: {bad_member}")
                if "word/document.xml" not in archive.namelist():
                    fail(f"missing document body in {path.name}")
                core = archive.read("docProps/core.xml").decode("utf-8", errors="replace")
                if "Resume Forge" not in core:
                    fail(f"project metadata missing from {path.name}")
                for marker in BANNED_TEXT | {"OpenAI", "Yitian Wu"}:
                    if marker.lower() in core.lower():
                        fail(f"private or stale metadata {marker!r} found in {path.name}")
                for name in archive.namelist():
                    if not name.endswith(".rels"):
                        continue
                    relationships = archive.read(name).decode("utf-8", errors="replace")
                    if 'TargetMode="External"' in relationships:
                        fail(f"external relationship found in {path.name}: {name}")
                bad = archive.testzip()
                if bad:
                    fail(f"corrupt member in {path.name}: {bad}")
        except BadZipFile as exc:
            fail(f"invalid DOCX archive {path.name}: {exc}")


def main() -> None:
    validate_structure()
    validate_text_privacy()
    validate_docx()
    print("Resume Forge release validation passed.")


if __name__ == "__main__":
    main()
