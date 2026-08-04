# Resume Forge

[![Validate](https://github.com/ywutian/resume-forge/actions/workflows/validate.yml/badge.svg)](https://github.com/ywutian/resume-forge/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

Resume Forge is a reusable Codex skill for building truthful, job-tailored technical resumes. It combines evidence handling, role analysis, experience selection, technical writing, ATS-aware layout selection, DOCX generation, PDF verification, and concise application answers in one standard workflow.

## What it includes

- A 12-stage workflow with explicit intake, evidence, selection, content, artifact, and QA gates.
- Claim-level safeguards for dates, metrics, ownership, production status, and sensitive application fields.
- Role-aware experience scoring and page-budget rules.
- Technical bullet patterns for AI/ML, agents, backend, distributed systems, full stack, mobile, infrastructure, developer tools, and zero-to-one work.
- Six editable Word templates with different ATS and human-review tradeoffs.
- A portable candidate workspace for profiles, experience evidence, and claim tracking.
- A deterministic template builder and repository validation checks.

## Included layouts

| Template | Pages | ATS tier | Best use |
|---|---:|---|---|
| Classic ATS | 1 | High | Unknown portals and general technical applications |
| Timeline date rail | 1 | Medium-high | Experienced ICs with a strong chronological story |
| Research AI | 1 | High | AI/ML, research engineering, and applied-science roles |
| Product projects | 1 | Medium-high | Founding engineers and independent builders |
| Modern sidebar | 1 | Medium | Referrals, portfolios, and human-first review |
| Senior engineer | 2 | High | Staff+, platform, architecture, and technical leadership |

Resume Forge defaults to the Classic ATS layout when the submission system is unknown. Designed layouts are selected only when the channel can tolerate their parsing tradeoffs.

## Install

Download `resume-forge.zip` from the latest GitHub Release, extract it, and copy the inner `resume-forge` folder into your Codex skills directory:

```text
$CODEX_HOME/skills/resume-forge
```

When `CODEX_HOME` is not configured, the usual personal location is:

```text
~/.codex/skills/resume-forge
```

Restart or refresh Codex after installation so the skill can be discovered.

## Use

Invoke the skill explicitly with a resume and job description:

```text
Use $resume-forge to tailor my technical resume for this role and produce verified DOCX/PDF artifacts.
```

It also supports narrower requests such as:

- audit this resume without editing files;
- rewrite these engineering bullets without inventing metrics;
- select the best bundled layout for this application channel;
- create concise application-form answers from the same verified fact set.

## Repository structure

```text
resume-forge/
├── README.md
├── LICENSE
├── CONTRIBUTING.md
├── resume-forge/          # Installable Codex skill
│   ├── SKILL.md
│   ├── agents/
│   ├── assets/
│   ├── references/
│   └── scripts/
├── scripts/               # Release packaging
└── tests/                 # Privacy and structure validation
```

## Rebuild the Word templates

The bundled templates are ready to use; rebuilding is optional and only needed when changing layout tokens or template content.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python resume-forge/scripts/build_resume_templates.py
python tests/validate_release.py
```

Template changes should be rendered and visually reviewed in Word, LibreOffice, or the Codex document-rendering workflow before release.

## Accuracy and privacy

Resume Forge is intentionally conservative:

- It does not infer employment, ownership, production use, motivation, work authorization, or metrics.
- It keeps unresolved claims out of final materials or phrases them conservatively.
- It does not contain a real candidate profile, private resume, personal path, email address, or employer evidence.
- Bundled Word files use placeholders and project-level metadata only.

Users are responsible for reviewing generated resumes before submitting them. ATS behavior varies by platform, and no template can guarantee parsing or hiring outcomes.

## Contributing

Issues and pull requests are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) before changing workflow rules or Word layouts. Do not attach an unredacted personal resume to a public issue.

## License

Resume Forge is released under the [MIT License](LICENSE).
