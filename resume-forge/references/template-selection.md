# Template selection

Choose one bundled template before creating a new resume artifact. Treat the selected DOCX as the design authority. Copy it to the working directory and replace its placeholders without editing the asset in place.

## Templates

| Template | Pages | ATS tier | Best for | Layout |
|---|---:|---|---|---|
| `classic-ats-one-page.docx` | 1 | High | General software-engineering applications and unknown portals | Centered identity block and compact single-column hierarchy |
| `timeline-date-rail-one-page.docx` | 1 | Medium-high | Experienced ICs with a clear chronological story | Full-width masthead plus a left date rail and indented experience stream |
| `research-ai-one-page.docx` | 1 | High | AI/ML, research engineering, applied science, graduate profiles | Academic serif layout with publications and research-first hierarchy |
| `product-projects-one-page.docx` | 1 | Medium-high | Founding engineers, product engineers, independent builders | Dark masthead and bordered project cards in one text stream |
| `modern-sidebar-two-column.docx` | 1 | Medium | Direct outreach, referrals, portfolios, and design-aware teams | True Word two-column section: compact profile rail plus main experience column |
| `senior-engineer-two-page.docx` | 2 | High | Staff+, platform leads, architects, engineering leaders | Spacious two-page hierarchy with running header and page numbers |

Assets live under `assets/resume-templates/`. Read `layout-style-system.md` for the exact layout anatomy and editable style rules.

## ATS tiers

- **High:** single text stream, conventional headings, no columns or card-dependent reading order. Use for automated portals by default.
- **Medium-high:** one Word text stream with strong geometric treatments such as cards or a date rail. Usually readable by modern systems, but PDF extraction can reorder short rail fields; use the classic template when the parser is unknown.
- **Medium:** multiple Word columns with a defined left-to-right reading order. Prefer for human-first delivery, referrals, portfolio packets, or when the platform accepts designed resumes.

## Decision rules

1. Preserve an existing resume's format when the user asks for a content-only edit or explicitly wants the current design retained.
2. Choose `classic-ats-one-page.docx` when no stronger archetype applies or the submission system is unknown.
3. Choose `timeline-date-rail-one-page.docx` when chronology and progression are central and the channel is known to tolerate designed resumes.
4. Choose `product-projects-one-page.docx` when independent products, end-to-end ownership, or zero-to-one work is the strongest evidence.
5. Choose `research-ai-one-page.docx` when publications, experiments, models, datasets, evaluations, or research institutions are central.
6. Choose `modern-sidebar-two-column.docx` only for human-first or design-tolerant channels.
7. Choose `senior-engineer-two-page.docx` when the candidate has enough leadership and system scope to justify two substantive pages.

## Adaptation rules

- Replace every bracketed placeholder and remove any unused section.
- Preserve the selected template's layout primitives, named styles, column order, accent palette, and spacing rhythm.
- Reorder complete sections only when the selection rules justify it.
- Adjust spacing after content selection; do not shrink type to preserve weak content.
- Ensure all text remains readable in grayscale.
- Do not add photos, rating bars, icon-only contact information, charts, floating text boxes, or layout tables.
- Keep dates separate from project activity dates when the distinction matters.
- For the two-column template, keep concise profile material in the left column and substantive evidence in the right column. Do not reverse the flow.

## Page-count gate

For one-page templates, render exactly one page. For the senior template, require two content-rich pages; switch to a one-page template if page two would be sparse. Never preserve a page count by adding filler.

## Verification

After filling a template:

- render every page and inspect it at 100%;
- verify no placeholder remains;
- confirm section headings and bullets remain real Word styles/numbering;
- confirm column flow, date rails, bands, and card borders render correctly;
- confirm all links and PDF text are usable;
- confirm dates, titles, metrics, and ownership against the evidence set;
- verify the final PDF was exported from the current DOCX.
