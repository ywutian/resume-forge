# Layout style system

Use the bundled DOCX as the source of truth. Preserve its Word-native layout primitives instead of approximating the appearance with spaces, repeated characters, images, or floating text boxes.

## Layout families

### Centered classic

- Use one full-width text stream.
- Center the name, role, and contact block.
- Use thin section rules and right-aligned date tabs.
- Keep color limited to headings and rules.

### Date rail timeline

- Use one full-width text stream.
- Reserve a narrow left rail for dates and a wider right field for roles and evidence.
- Implement alignment with named indents and tab stops.
- Continue a subtle left border through entry detail and bullet paragraphs.
- Do not fake the rail with spaces or a layout table.

### Academic research

- Use a serif body with restrained navy headings.
- Prioritize research profile, methods, publications, systems, and education.
- Keep citations as normal paragraphs; do not shrink publications into unreadable footnotes.

### Product cards

- Use one full-width text stream beneath a dark masthead.
- Build cards from paragraph shading, a shared left border, and consistent internal indents.
- Keep every card's content in normal paragraphs and real numbered bullets.
- Avoid floating shapes and tables.

### Two-column sidebar

- Use a full-width masthead followed by a continuous Word section with two explicit columns.
- Flow the left column first: Profile, Skills, Domains, Education.
- Insert a real column break, then flow the main column: Experience and Selected Work.
- Keep the left column concise; long bullets belong in the main column.
- Treat this as ATS tier Medium and avoid it for unknown automated portals.

### Senior two-page

- Use one full-width text stream on both pages.
- Carry a quiet running header and real page-number field.
- Reserve page one for current scope and the strongest leadership evidence.
- Use page two for earlier experience, architecture/products, skills, and education.

## Style tokens

Each template defines exact values in `scripts/build_resume_templates.py` for:

- page size and margins;
- base font and body size;
- section heading size, color, and spacing;
- line spacing and bullet spacing;
- accent, muted, fill, and border colors;
- column widths or date-rail indents where applicable.

Treat changes to these tokens as named layout changes. Apply them consistently across the complete template.

## Safe editing

- Copy the template before editing.
- Replace text inside existing styled paragraphs whenever possible.
- Duplicate a complete entry or card block when adding content; do not construct one line at a time with manual formatting.
- Preserve real `Heading 1` paragraphs and numbering definitions.
- Preserve continuous section breaks and the column break in the sidebar template.
- Remove an entire unused card, entry, or section cleanly; do not leave empty borders or shaded paragraphs.
- Re-render after any change to margins, columns, indents, borders, shading, fonts, or page breaks.

## Accessibility and parsing

- Keep contact information as visible text.
- Keep every section title textual and conventional.
- Ensure accent fills retain strong contrast.
- Verify PDF text extraction follows the intended order.
- If extraction order or the target portal is uncertain, switch to a High-tier template.
