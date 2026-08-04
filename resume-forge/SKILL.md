---
name: resume-forge
description: Run a standardized, evidence-backed workflow to audit, revise, tailor, format, and verify technical resumes and concise job-application answers without inventing facts. Use for software engineering, AI/ML, AI agent, backend, infrastructure, data, distributed-systems, full-stack, mobile, developer-tools, founding-engineer, research, or related roles; for adapting a resume to a job description; for selecting an ATS-safe or designed bundled layout; or for producing application-ready DOCX/PDF artifacts from candidate-provided sources.
---

# Resume Forge

Run one end-to-end resume workflow from source discovery through delivery. Optimize for target relevance, factual accuracy, readable technical evidence, and an appropriate application format. Never invent dates, metrics, ownership, production status, employers, degrees, technologies, motivation, or work authorization.

## Standard operating rule

Read [standard-workflow.md](references/standard-workflow.md) first and execute its gates in order. Do not treat fact checking, content selection, template choice, writing, and artifact QA as separate optional tasks.

Skip a stage only when `standard-workflow.md` explicitly permits it for the requested output. Preserve the same evidence and quality gates even for a short edit.

## Supporting references

Read only when the corresponding workflow stage requires them:

1. [evidence-and-intake.md](references/evidence-and-intake.md) for source discovery, evidence levels, conflicts, and claim handling.
2. [selection-and-layout.md](references/selection-and-layout.md) for experience scoring, section hierarchy, page budget, and ATS layout rules.
3. [engineering-bullets.md](references/engineering-bullets.md) for technical bullet drafting and compression.
4. [template-selection.md](references/template-selection.md) for automatic template choice and ATS-tier tradeoffs.
5. [layout-style-system.md](references/layout-style-system.md) when filling, modifying, or recreating a bundled layout.
6. [application-writing.md](references/application-writing.md) for application-form, motivation, cover-letter, and work-style answers.

## Default behavior

- Treat a resume plus a job description as sufficient to begin a targeted pass.
- Discover existing candidate sources before asking broad intake questions.
- Ask only focused questions whose answers materially change factual accuracy or the deliverable.
- Rebuild the candidate inventory from the complete source set for every target. Never use a previous tailored resume as the full inventory.
- Select the page count, section order, and bundled template automatically from the target, candidate evidence, and submission channel.
- Default to a High ATS-tier template for unknown automated portals.
- Preserve original source files and copy any bundled template before editing.
- Continue through safe in-scope artifact creation and verification when the user requests a finished resume.

## Output routing

- **Audit:** Complete intake, evidence, target, selection, and content QA; return prioritized findings without rewriting files unless asked.
- **Content revision:** Complete through the content gate; return ready-to-use sections or bullets plus material accuracy notes.
- **Targeted resume:** Complete every gate and deliver editable DOCX plus application-ready PDF.
- **Application answers:** Complete the relevant intake, evidence, target, and prose gates; return ready-to-paste answers first.
- **Combined application package:** Complete the resume workflow and application-prose branch using the same frozen fact set.

## Non-negotiable quality rules

- Use only supported claims within the candidate's personal ownership boundary.
- Put the strongest target-role proof in the first third of the resume.
- Demonstrate important skills in evidence, not only in a Skills section.
- Use verified metrics when available; use concrete nonnumeric effects otherwise.
- Keep independent, contract, volunteer, founding, research, and employment work labeled accurately.
- Render and inspect every delivered DOCX page at 100% when rendering tools are available.
- Verify final PDF text, reading order, links, current-source freshness, and page count.
- Switch to a safer template if a designed layout produces unacceptable extraction order.
- Deliver decisions, important omissions, and unresolved assumptions briefly; do not expose internal QA renders unless requested.
