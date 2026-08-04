# Contributing to Resume Forge

Thank you for helping improve Resume Forge.

## Before opening an issue

- Search existing issues first.
- Remove names, emails, phone numbers, addresses, employer-confidential details, and authentication data from examples.
- Do not upload an unredacted resume or job-application record to a public issue.
- For template problems, include the template name, application channel, renderer, operating system, and a redacted screenshot when possible.

## Development setup

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python resume-forge/scripts/build_resume_templates.py
python tests/validate_release.py
```

## Change rules

- Keep `resume-forge/SKILL.md` concise and route detailed rules to direct references.
- Never add real candidate data, personal filesystem paths, secrets, or private evidence.
- Do not weaken claim, ownership, metric, or sensitive-field safeguards to improve keyword matching.
- Keep templates editable with Word-native paragraphs, styles, numbering, sections, columns, borders, and shading.
- Avoid floating text boxes, icon-only contact fields, rating bars, charts, layout tables, and embedded fonts.
- Preserve the Classic ATS template as the default for unknown automated portals.
- Rebuild all templates after changing `build_resume_templates.py`.
- Render and visually inspect every changed DOCX page before requesting review.

## Pull requests

Describe:

1. the problem being solved;
2. the workflow, reference, script, or template changed;
3. how factual safety and ATS behavior were preserved;
4. the validation and visual checks performed.

Keep unrelated changes in separate pull requests.
