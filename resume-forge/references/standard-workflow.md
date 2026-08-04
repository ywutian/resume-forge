# Standard resume workflow

Execute this workflow in order. Each stage produces a defined internal output and ends with a gate. Do not draft before the evidence and target gates pass, and do not deliver an artifact before the QA gate passes.

## Contents

1. Route the request
2. Intake and deliverable contract
3. Discover sources and freeze facts
4. Analyze the target
5. Rebuild and select the evidence portfolio
6. Choose narrative, page budget, and layout
7. Draft the resume
8. Run content QA
9. Create artifacts
10. Render and verify
11. Deliver and maintain sources
12. Output variants and stop rules

## 1. Route the request

Classify the requested output:

- audit only;
- content revision without files;
- general resume build without a job description;
- job-targeted resume;
- application answers;
- combined resume and application package.

Use the full pipeline for a job-targeted resume or combined package. For a general resume, use the candidate's confirmed target roles in place of a specific job description. Apply the stop rules in section 12 only after the required quality gates pass.

## 2. Intake and deliverable contract

Establish:

- target role, company, level, location, and language when available;
- submission channel: unknown ATS portal, known portal, email/referral, portfolio, recruiter, or direct hiring-manager outreach;
- requested outputs: content, DOCX, PDF, application answers, or a combination;
- locale and page size: US Letter by default for US roles, otherwise infer from the target market or user preference;
- explicit page-count or format constraints;
- source and output locations.

Start with one existing resume plus the job description when that is all the user provides. Discover missing context from the workspace before asking questions.

### Intake gate

Pass when the target or general positioning, requested outputs, submission channel, and available source set are clear enough to proceed. Keep unknown sensitive fields unresolved.

## 3. Discover sources and freeze facts

Read `evidence-and-intake.md`.

1. Locate the master resume, candidate profile, experience library, timeline, claim ledger, project evidence, portfolio links, and relevant older resumes.
2. If no structured workspace exists, copy `assets/candidate-workspace-template/` to a task-local or user-approved location and populate only what the current task needs.
3. Normalize each material claim into confirmed, documented, work-evidenced, existing-resume-only, or unresolved.
4. Resolve conflicts using the source hierarchy.
5. Record the ownership boundary, date scope, disclosure status, and metric status.
6. Exclude unresolved high-risk claims or phrase them conservatively.

Do not treat public product pages, repositories, or team results as proof of employment or sole ownership.

### Evidence gate

Pass when every material claim considered for the resume has a known evidence level and ownership boundary. Ask a focused question only when an unresolved claim would materially change selection or wording.

## 4. Analyze the target

For a job-specific task, read the complete job description and create an internal target brief containing:

- three to five primary hiring signals;
- must-have and preferred qualifications;
- repeated responsibilities and explicit outcomes;
- product/domain context and operating style;
- required languages, frameworks, platforms, or credentials;
- likely concerns or gaps in the candidate's current positioning;
- the one-sentence candidate narrative this resume should prove.

Weight requirements by repetition, placement, specificity, and business relevance. Do not optimize for raw keyword count.

For a general resume, create the same brief from the candidate's confirmed target-role family and strongest durable evidence.

### Target gate

Pass when the resume has one clear audience, one primary narrative, and a prioritized requirement map.

## 5. Rebuild and select the evidence portfolio

Read `selection-and-layout.md`.

1. Reconstruct the complete candidate inventory from the source set.
2. Separate formal employment, independent products, contract work, research, open source, publications, education, awards, and credentials.
3. Score each relevant entry for target relevance, production/evaluation evidence, ownership, recency, complementary value, and claim risk.
4. Classify each entry as core, target-role priority, rotating option, or omitted with a reason.
5. Give each selected entry a distinct narrative job such as product ownership, system design, evaluation, reliability, infrastructure, customer execution, research depth, or leadership.
6. Preserve career anchors and compare value before omitting formal employment.

### Selection gate

Pass when the selected portfolio covers the primary target signals without repetitive evidence and every important omission is intentional.

## 6. Choose narrative, page budget, and layout

Read `template-selection.md` and, when an artifact will be created, `layout-style-system.md`.

Decide automatically:

- targeted professional title;
- whether a summary solves a real positioning problem;
- section order;
- one or two pages;
- content allocation by entry;
- ATS compatibility tier;
- bundled DOCX template.

Default to `classic-ats-one-page.docx` for an unknown portal. Use designed layouts only when the submission channel tolerates them. Use the senior two-page template only when the second page will contain substantive, relevant evidence.

### Layout gate

Pass when the template, page count, section order, ATS tier, and content budget all support the target narrative. Do not ask the user to choose among templates unless the human-first versus ATS-safe tradeoff cannot be inferred.

## 7. Draft the resume

Read `engineering-bullets.md`.

Draft in this order:

1. targeted title and optional summary;
2. strongest experience or product entry;
3. remaining selected entries;
4. Skills supported by experience;
5. Education, publications, awards, or credentials;
6. contact fields and approved links.

For each bullet, show a concrete artifact or decision, the technical mechanism, and a supported impact. Keep one primary achievement per bullet. Use verified metrics when available and concrete engineering or user effects when not.

Do not copy job-description language, create keyword chains, or present team capability as sole ownership.

For application answers, branch to `application-writing.md` after freezing the same evidence and target set. Do not write application prose in bullet style.

### Draft gate

Pass when the first third proves the target role, important skills appear in evidence, tense and attribution are consistent, and every strong claim is supported.

## 8. Run content QA

Audit the draft in four passes:

### Accuracy

- dates, titles, organizations, degrees, technologies, metrics, links, and ownership match the frozen fact set;
- unresolved sensitive or legal fields remain unanswered;
- independent and formal work are labeled truthfully.

### Target fit

- primary hiring signals are directly evidenced;
- missing requirements are honestly absent rather than hidden by keywords;
- the strongest evidence appears early.

### Writing

- bullets sound natural when read aloud;
- mechanisms explain how the work was done;
- duplicated claims and generic adjectives are removed;
- most bullets fit one or two rendered lines after layout.

### Selection

- no selected entry is merely repetitive;
- no career anchor was omitted accidentally;
- page space is allocated by value rather than symmetry.

### Content gate

Pass when the content is factually safe, target-specific, nonrepetitive, and ready to place into a document.

## 9. Create artifacts

When files are requested:

1. Copy the selected bundled DOCX template to the working output location. Never edit the bundled asset.
2. Preserve its named styles, numbering, section breaks, column flow, borders, shading, and page furniture.
3. Replace every bracketed placeholder.
4. Remove unused entry, card, rail, column, or section blocks cleanly.
5. Add working descriptive hyperlinks for approved contact and public evidence.
6. Preserve an editable DOCX source.
7. Export the PDF from the current DOCX.

Use the dedicated document skill for DOCX creation/editing and the dedicated PDF skill for final PDF inspection when available.

### Artifact gate

Pass when no placeholder remains, the current content occupies the intended layout, and the DOCX and PDF represent the same version.

## 10. Render and verify

Render every DOCX page and inspect at 100%.

Verify:

- expected page count;
- no clipping, overlap, broken glyphs, or awkward wrapping;
- no sparse final page while strong evidence remains;
- no unreadable crowding;
- stable bands, cards, rails, columns, headers, footers, and page breaks;
- searchable PDF text and acceptable extraction order;
- conventional reading order for the selected ATS tier;
- working links;
- final dates, names, titles, technologies, and ownership;
- current DOCX-to-PDF freshness rather than a stale export.

If a designed template extracts poorly for the submission channel, switch to a safer template and repeat artifact creation and verification.

### QA gate

Pass only after the latest exported version completes visual, structural, factual, and extraction checks.

## 11. Deliver and maintain sources

Deliver the requested artifacts first. For a completed resume package, provide:

- editable DOCX;
- application-ready PDF;
- a brief summary of selection, ordering, page-count, and template decisions;
- important omitted evidence, especially omitted formal roles;
- material assumptions or unresolved claims.

Do not expose internal QA renders or temporary files unless requested.

When the user has designated a canonical candidate workspace for ongoing maintenance, record durable confirmations in the relevant fact or claim file. Otherwise preserve the source library and report the confirmation with the current deliverable. Keep original resumes unchanged.

### Delivery gate

Pass when the user has the requested usable output and can understand any material omission or unresolved risk without reading internal notes.

## 12. Output variants and stop rules

- **Audit only:** Stop after content QA and return evidence-backed findings and priorities. Do not create files unless requested.
- **Content revision:** Stop after the content gate and return ready-to-paste content plus only material accuracy notes.
- **Application answers:** Stop after the prose accuracy and tone check unless a document is requested.
- **Full or targeted resume:** Complete every gate.
- **Combined package:** Complete every resume gate and the application-prose branch from the same frozen facts.

Never stop early merely because the current resume already looks polished. Verify facts, target fit, selection, and output quality appropriate to the requested deliverable.
