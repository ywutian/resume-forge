#!/usr/bin/env python3
"""Build the portable ATS-aware DOCX layout assets bundled with this skill."""

from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK, WD_TAB_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


ROOT = Path(__file__).resolve().parents[1]
OUTPUT_DIR = ROOT / "assets" / "resume-templates"


CONFIGS = {
    "classic": {
        "base_preset": "compact_reference_guide",
        "font": "Arial",
        "body_size": 9.4,
        "accent": "244A73",
        "muted": "4B5563",
        "margin": 0.55,
        "section_size": 10.7,
        "section_before": 6,
        "section_after": 3,
        "line_spacing": 1.02,
        "bullet_after": 1.5,
    },
    "product": {
        "base_preset": "compact_reference_guide",
        "font": "Arial",
        "body_size": 9.5,
        "accent": "0F6B66",
        "muted": "44545A",
        "margin": 0.58,
        "section_size": 10.8,
        "section_before": 7,
        "section_after": 3,
        "line_spacing": 1.03,
        "bullet_after": 1.7,
    },
    "research": {
        "base_preset": "standard_business_brief",
        "font": "Cambria",
        "body_size": 9.5,
        "accent": "1E3A5F",
        "muted": "535D6B",
        "margin": 0.62,
        "section_size": 10.8,
        "section_before": 7,
        "section_after": 3,
        "line_spacing": 1.03,
        "bullet_after": 1.7,
    },
    "senior": {
        "base_preset": "standard_business_brief",
        "font": "Arial",
        "body_size": 10.0,
        "accent": "183B5B",
        "muted": "4A5968",
        "margin": 0.68,
        "section_size": 11.2,
        "section_before": 9,
        "section_after": 4,
        "line_spacing": 1.06,
        "bullet_after": 2.2,
    },
    "timeline": {
        "base_preset": "compact_reference_guide",
        "font": "Arial",
        "body_size": 9.5,
        "accent": "7A3E2D",
        "muted": "5E514C",
        "fill": "F6EEE9",
        "margin": 0.58,
        "section_size": 10.8,
        "section_before": 7,
        "section_after": 3,
        "line_spacing": 1.03,
        "bullet_after": 1.7,
    },
    "sidebar": {
        "base_preset": "standard_business_brief",
        "font": "Arial",
        "body_size": 9.2,
        "accent": "3F4B68",
        "muted": "5E6678",
        "fill": "EEF1F6",
        "margin": 0.55,
        "section_size": 10.4,
        "section_before": 6,
        "section_after": 3,
        "line_spacing": 1.02,
        "bullet_after": 1.5,
    },
}


def rgb(hex_value):
    return RGBColor.from_string(hex_value)


def set_run_font(run, cfg, size=None, bold=None, italic=None, color=None):
    font_name = cfg["font"]
    run.font.name = font_name
    run._element.get_or_add_rPr().rFonts.set(qn("w:ascii"), font_name)
    run._element.get_or_add_rPr().rFonts.set(qn("w:hAnsi"), font_name)
    run._element.get_or_add_rPr().rFonts.set(qn("w:eastAsia"), font_name)
    run.font.size = Pt(size if size is not None else cfg["body_size"])
    if bold is not None:
        run.bold = bold
    if italic is not None:
        run.italic = italic
    run.font.color.rgb = rgb(color or "111827")


def set_cell_free_document_properties(doc, cfg):
    section = doc.sections[0]
    section.page_width = Inches(8.5)
    section.page_height = Inches(11)
    section.top_margin = Inches(cfg["margin"])
    section.bottom_margin = Inches(cfg["margin"])
    section.left_margin = Inches(cfg["margin"])
    section.right_margin = Inches(cfg["margin"])
    section.header_distance = Inches(0.28)
    section.footer_distance = Inches(0.3)

    normal = doc.styles["Normal"]
    normal.font.name = cfg["font"]
    normal._element.rPr.rFonts.set(qn("w:ascii"), cfg["font"])
    normal._element.rPr.rFonts.set(qn("w:hAnsi"), cfg["font"])
    normal._element.rPr.rFonts.set(qn("w:eastAsia"), cfg["font"])
    normal.font.size = Pt(cfg["body_size"])
    normal.paragraph_format.space_before = Pt(0)
    normal.paragraph_format.space_after = Pt(0)
    normal.paragraph_format.line_spacing = cfg["line_spacing"]

    heading = doc.styles["Heading 1"]
    heading.font.name = cfg["font"]
    heading._element.rPr.rFonts.set(qn("w:ascii"), cfg["font"])
    heading._element.rPr.rFonts.set(qn("w:hAnsi"), cfg["font"])
    heading._element.rPr.rFonts.set(qn("w:eastAsia"), cfg["font"])
    heading.font.size = Pt(cfg["section_size"])
    heading.font.bold = True
    heading.font.color.rgb = rgb(cfg["accent"])
    heading.font.all_caps = True
    heading.paragraph_format.space_before = Pt(cfg["section_before"])
    heading.paragraph_format.space_after = Pt(cfg["section_after"])
    heading.paragraph_format.keep_with_next = True

    for style_name in ("Entry Header", "Entry Detail", "Compact Text"):
        if style_name not in doc.styles:
            doc.styles.add_style(style_name, WD_STYLE_TYPE.PARAGRAPH)
    entry = doc.styles["Entry Header"]
    entry.base_style = normal
    entry.paragraph_format.space_before = Pt(2.5)
    entry.paragraph_format.space_after = Pt(0.5)
    entry.paragraph_format.keep_with_next = True
    detail = doc.styles["Entry Detail"]
    detail.base_style = normal
    detail.paragraph_format.space_after = Pt(1.4)
    detail.paragraph_format.keep_with_next = True
    compact = doc.styles["Compact Text"]
    compact.base_style = normal
    compact.paragraph_format.space_after = Pt(1.5)

    doc.core_properties.title = "Resume Forge Technical Resume Template"
    doc.core_properties.subject = "Reusable ATS-aware technical resume template"
    doc.core_properties.author = "Resume Forge"
    doc.core_properties.last_modified_by = "Resume Forge"
    doc.core_properties.keywords = "resume, technical, ATS, template"
    return section


def add_bottom_border(paragraph, color, size=8, space=2):
    p_pr = paragraph._p.get_or_add_pPr()
    borders = p_pr.find(qn("w:pBdr"))
    if borders is None:
        borders = OxmlElement("w:pBdr")
        p_pr.append(borders)
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), str(size))
    bottom.set(qn("w:space"), str(space))
    bottom.set(qn("w:color"), color)
    borders.append(bottom)


def shade_paragraph(paragraph, fill):
    p_pr = paragraph._p.get_or_add_pPr()
    shading = p_pr.find(qn("w:shd"))
    if shading is None:
        shading = OxmlElement("w:shd")
        p_pr.append(shading)
    shading.set(qn("w:val"), "clear")
    shading.set(qn("w:color"), "auto")
    shading.set(qn("w:fill"), fill)


def add_left_border(paragraph, color, size=12, space=7):
    p_pr = paragraph._p.get_or_add_pPr()
    borders = p_pr.find(qn("w:pBdr"))
    if borders is None:
        borders = OxmlElement("w:pBdr")
        p_pr.append(borders)
    left = OxmlElement("w:left")
    left.set(qn("w:val"), "single")
    left.set(qn("w:sz"), str(size))
    left.set(qn("w:space"), str(space))
    left.set(qn("w:color"), color)
    borders.append(left)


def set_columns(section, left_twips, gap_twips, right_twips):
    sect_pr = section._sectPr
    existing = sect_pr.find(qn("w:cols"))
    if existing is not None:
        sect_pr.remove(existing)
    cols = OxmlElement("w:cols")
    cols.set(qn("w:num"), "2")
    cols.set(qn("w:equalWidth"), "0")
    first = OxmlElement("w:col")
    first.set(qn("w:w"), str(left_twips))
    first.set(qn("w:space"), str(gap_twips))
    second = OxmlElement("w:col")
    second.set(qn("w:w"), str(right_twips))
    cols.extend([first, second])
    sect_pr.append(cols)


def add_section(doc, title, cfg, rule=True):
    p = doc.add_paragraph(style="Heading 1")
    run = p.add_run(title)
    set_run_font(run, cfg, size=cfg["section_size"], bold=True, color=cfg["accent"])
    run.font.all_caps = True
    if rule:
        add_bottom_border(p, cfg["accent"], size=6, space=2)
    return p


def create_bullet_num_id(doc, left_twips=270, hanging_twips=135):
    numbering = doc.part.numbering_part.element
    abstract_ids = [int(el.get(qn("w:abstractNumId"))) for el in numbering.findall(qn("w:abstractNum"))]
    num_ids = [int(el.get(qn("w:numId"))) for el in numbering.findall(qn("w:num"))]
    abstract_id = max(abstract_ids, default=0) + 1
    num_id = max(num_ids, default=0) + 1

    abstract = OxmlElement("w:abstractNum")
    abstract.set(qn("w:abstractNumId"), str(abstract_id))
    multi = OxmlElement("w:multiLevelType")
    multi.set(qn("w:val"), "singleLevel")
    abstract.append(multi)
    lvl = OxmlElement("w:lvl")
    lvl.set(qn("w:ilvl"), "0")
    start = OxmlElement("w:start")
    start.set(qn("w:val"), "1")
    num_fmt = OxmlElement("w:numFmt")
    num_fmt.set(qn("w:val"), "bullet")
    lvl_text = OxmlElement("w:lvlText")
    lvl_text.set(qn("w:val"), "•")
    lvl_jc = OxmlElement("w:lvlJc")
    lvl_jc.set(qn("w:val"), "left")
    p_pr = OxmlElement("w:pPr")
    tabs = OxmlElement("w:tabs")
    tab = OxmlElement("w:tab")
    tab.set(qn("w:val"), "num")
    tab.set(qn("w:pos"), str(left_twips))
    tabs.append(tab)
    ind = OxmlElement("w:ind")
    ind.set(qn("w:left"), str(left_twips))
    ind.set(qn("w:hanging"), str(hanging_twips))
    p_pr.extend([tabs, ind])
    r_pr = OxmlElement("w:rPr")
    fonts = OxmlElement("w:rFonts")
    fonts.set(qn("w:ascii"), "Arial")
    fonts.set(qn("w:hAnsi"), "Arial")
    r_pr.append(fonts)
    lvl.extend([start, num_fmt, lvl_text, lvl_jc, p_pr, r_pr])
    abstract.append(lvl)
    numbering.append(abstract)

    num = OxmlElement("w:num")
    num.set(qn("w:numId"), str(num_id))
    abstract_ref = OxmlElement("w:abstractNumId")
    abstract_ref.set(qn("w:val"), str(abstract_id))
    num.append(abstract_ref)
    numbering.append(num)
    return num_id


def add_bullet(doc, text, cfg, num_id):
    p = doc.add_paragraph(style="Normal")
    p.paragraph_format.space_after = Pt(cfg["bullet_after"])
    p.paragraph_format.line_spacing = cfg["line_spacing"]
    p.paragraph_format.keep_together = True
    p_pr = p._p.get_or_add_pPr()
    num_pr = OxmlElement("w:numPr")
    ilvl = OxmlElement("w:ilvl")
    ilvl.set(qn("w:val"), "0")
    num_id_el = OxmlElement("w:numId")
    num_id_el.set(qn("w:val"), str(num_id))
    num_pr.extend([ilvl, num_id_el])
    p_pr.append(num_pr)
    set_run_font(p.add_run(text), cfg)
    return p


def add_header_block(doc, cfg, alignment="center", subtitle=None):
    align = WD_ALIGN_PARAGRAPH.CENTER if alignment == "center" else WD_ALIGN_PARAGRAPH.LEFT
    name = doc.add_paragraph()
    name.alignment = align
    name.paragraph_format.space_after = Pt(1)
    name_run = name.add_run("[CANDIDATE NAME]")
    set_run_font(name_run, cfg, size=21 if alignment == "center" else 23, bold=True, color=cfg["accent"])
    name_run.font.all_caps = alignment == "center"

    target = doc.add_paragraph()
    target.alignment = align
    target.paragraph_format.space_after = Pt(2)
    set_run_font(target.add_run(subtitle or "[TARGET TECHNICAL ROLE]"), cfg, size=10.5, bold=True, color=cfg["muted"])

    contact = doc.add_paragraph()
    contact.alignment = align
    contact.paragraph_format.space_after = Pt(3)
    set_run_font(
        contact.add_run("[City, Region]  |  [email@example.com]  |  [+1 555 000 0000]  |  [LinkedIn]  |  [Portfolio]"),
        cfg,
        size=8.7,
        color=cfg["muted"],
    )
    add_bottom_border(contact, cfg["accent"], size=7, space=3)


def add_banded_header(doc, cfg, subtitle, fill=None):
    band = fill or cfg["accent"]
    name = doc.add_paragraph()
    name.paragraph_format.left_indent = Inches(0.12)
    name.paragraph_format.right_indent = Inches(0.12)
    name.paragraph_format.space_before = Pt(6)
    name.paragraph_format.space_after = Pt(1)
    shade_paragraph(name, band)
    set_run_font(name.add_run("[CANDIDATE NAME]"), cfg, size=23, bold=True, color="FFFFFF")

    role = doc.add_paragraph()
    role.paragraph_format.left_indent = Inches(0.12)
    role.paragraph_format.right_indent = Inches(0.12)
    role.paragraph_format.space_after = Pt(1)
    shade_paragraph(role, band)
    set_run_font(role.add_run(subtitle), cfg, size=10.6, bold=True, color="EAF1F6")

    contact = doc.add_paragraph()
    contact.paragraph_format.left_indent = Inches(0.12)
    contact.paragraph_format.right_indent = Inches(0.12)
    contact.paragraph_format.space_after = Pt(5)
    shade_paragraph(contact, band)
    set_run_font(contact.add_run("[City, Region]  |  [email@example.com]  |  [+1 555 000 0000]  |  [LinkedIn]  |  [Portfolio]"), cfg, size=8.7, color="FFFFFF")


def add_text(doc, text, cfg, size=None, bold=False, italic=False, color=None, after=1.5):
    p = doc.add_paragraph(style="Compact Text")
    p.paragraph_format.space_after = Pt(after)
    set_run_font(p.add_run(text), cfg, size=size, bold=bold, italic=italic, color=color)
    return p


def add_entry(doc, cfg, left, right, detail=None, accent_left=False, width=None):
    p = doc.add_paragraph(style="Entry Header")
    content_width = width if width is not None else 8.5 - 2 * cfg["margin"]
    p.paragraph_format.tab_stops.add_tab_stop(Inches(content_width), WD_TAB_ALIGNMENT.RIGHT)
    set_run_font(p.add_run(left), cfg, size=cfg["body_size"] + 0.3, bold=True, color=cfg["accent"] if accent_left else "111827")
    set_run_font(p.add_run("\t" + right), cfg, size=cfg["body_size"] - 0.2, bold=True, color=cfg["muted"])
    if detail:
        d = doc.add_paragraph(style="Entry Detail")
        set_run_font(d.add_run(detail), cfg, size=cfg["body_size"] - 0.2, italic=True, color=cfg["muted"])
    return p


def style_card(paragraph, cfg):
    shade_paragraph(paragraph, "EAF5F3")
    add_left_border(paragraph, cfg["accent"], size=18, space=6)
    paragraph.paragraph_format.right_indent = Inches(0.1)


def add_card_header(doc, cfg, title, date, detail):
    p = doc.add_paragraph(style="Entry Header")
    width = 8.5 - 2 * cfg["margin"] - 0.22
    p.paragraph_format.tab_stops.add_tab_stop(Inches(width), WD_TAB_ALIGNMENT.RIGHT)
    set_run_font(p.add_run(title), cfg, size=cfg["body_size"] + 0.4, bold=True, color=cfg["accent"])
    set_run_font(p.add_run("\t" + date), cfg, size=cfg["body_size"] - 0.2, bold=True, color=cfg["muted"])
    style_card(p, cfg)
    d = doc.add_paragraph(style="Entry Detail")
    set_run_font(d.add_run(detail), cfg, size=cfg["body_size"] - 0.2, italic=True, color=cfg["muted"])
    style_card(d, cfg)


def add_card_bullet(doc, text, cfg, num_id, last=False):
    p = add_bullet(doc, text, cfg, num_id)
    style_card(p, cfg)
    if last:
        p.paragraph_format.space_after = Pt(4)
    return p


def add_timeline_entry(doc, cfg, date, title, detail, bullets, num_id):
    heading = doc.add_paragraph(style="Entry Header")
    heading.paragraph_format.tab_stops.add_tab_stop(Inches(1.22), WD_TAB_ALIGNMENT.LEFT)
    set_run_font(heading.add_run(date), cfg, size=8.8, bold=True, color=cfg["accent"])
    set_run_font(heading.add_run("\t" + title), cfg, size=cfg["body_size"] + 0.4, bold=True, color="111827")
    info = doc.add_paragraph(style="Entry Detail")
    info.paragraph_format.left_indent = Inches(1.22)
    add_left_border(info, cfg["accent"], size=9, space=5)
    set_run_font(info.add_run(detail), cfg, size=cfg["body_size"] - 0.2, italic=True, color=cfg["muted"])
    for text in bullets:
        p = add_bullet(doc, text, cfg, num_id)
        add_left_border(p, cfg["accent"], size=9, space=5)


def add_skills(doc, cfg, rows):
    for label, value in rows:
        p = doc.add_paragraph(style="Compact Text")
        p.paragraph_format.space_after = Pt(1)
        set_run_font(p.add_run(label + ": "), cfg, bold=True, color=cfg["accent"])
        set_run_font(p.add_run(value), cfg)


def add_page_field(paragraph):
    paragraph.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    fld = OxmlElement("w:fldSimple")
    fld.set(qn("w:instr"), "PAGE")
    run = OxmlElement("w:r")
    text = OxmlElement("w:t")
    text.text = "1"
    run.append(text)
    fld.append(run)
    paragraph._p.append(fld)


def build_classic():
    cfg = CONFIGS["classic"]
    doc = Document()
    set_cell_free_document_properties(doc, cfg)
    num_id = create_bullet_num_id(doc)
    add_header_block(doc, cfg, alignment="center")

    add_section(doc, "Professional Summary", cfg)
    add_text(doc, "[Two concise lines positioning years of experience, target domain, strongest system scope, and verified impact.]", cfg, after=2)

    add_section(doc, "Technical Skills", cfg)
    add_skills(doc, cfg, [
        ("Languages", "[Language 1], [Language 2], [Language 3]"),
        ("Systems", "[Frameworks], [Databases], [Cloud/Infrastructure], [AI/ML tools]"),
    ])

    add_section(doc, "Professional Experience", cfg)
    add_entry(doc, cfg, "[ROLE TITLE] - [COMPANY]", "[Month YYYY - Present]", "[City, Region] | [Team or product context]")
    add_bullet(doc, "Built [concrete system or product] using [technical mechanism], enabling [verified engineering or user impact].", cfg, num_id)
    add_bullet(doc, "Designed [architecture, data path, or evaluation process] to handle [constraint], improving [supported result].", cfg, num_id)
    add_bullet(doc, "Established [reliability, observability, security, or cost control] that [specific operational effect].", cfg, num_id)
    add_entry(doc, cfg, "[EARLIER ROLE] - [COMPANY]", "[Month YYYY - Month YYYY]", "[City, Region] | [Team or domain]")
    add_bullet(doc, "Shipped [workflow or capability] across [system boundary], supporting [customer, team, or business outcome].", cfg, num_id)
    add_bullet(doc, "Improved [system or process] through [mechanism], resulting in [verified effect or metric].", cfg, num_id)

    add_section(doc, "Selected Projects", cfg)
    add_entry(doc, cfg, "[PROJECT NAME] | [Ownership label]", "[YYYY - YYYY]", "[One-line product or technical context]")
    add_bullet(doc, "Implemented [distinct technical contribution] with [mechanism], demonstrating [target-role capability].", cfg, num_id)

    add_section(doc, "Education", cfg)
    add_entry(doc, cfg, "[DEGREE] - [UNIVERSITY]", "[Graduation year]", "[Honors, research focus, or relevant detail only when useful]")
    return doc, "classic-ats-one-page.docx"


def build_product():
    cfg = CONFIGS["product"]
    doc = Document()
    set_cell_free_document_properties(doc, cfg)
    num_id = create_bullet_num_id(doc)
    add_banded_header(doc, cfg, "[FOUNDING / PRODUCT / FULL-STACK ENGINEER]")

    add_section(doc, "Technical Focus", cfg)
    add_skills(doc, cfg, [
        ("Product Systems", "[AI/agent workflows], [full-stack], [mobile], [platform capabilities]"),
        ("Engineering", "[Languages], [frameworks], [data], [cloud], [evaluation/observability]"),
    ])

    add_section(doc, "Product Experience", cfg)
    add_card_header(doc, cfg, "[PRODUCT NAME] | [Founder / Independent Product Engineer]", "[YYYY - Present]", "[Who it serves and the workflow it improves]")
    add_card_bullet(doc, "Scoped and shipped [end-to-end workflow] across [client/service/model boundary], enabling [supported user outcome].", cfg, num_id)
    add_card_bullet(doc, "Designed [architecture or agent harness] with [tools, state, evaluation, or recovery mechanisms] to [operational effect].", cfg, num_id)
    add_card_bullet(doc, "Turned [customer/operator feedback or failure mode] into [reusable product or platform capability].", cfg, num_id, last=True)
    add_card_header(doc, cfg, "[SECOND PRODUCT] | [Ownership label]", "[YYYY]", "[Distinct product problem or target-role signal]")
    add_card_bullet(doc, "Built [distinct mechanism] and validated it through [usage, tests, traces, or evaluation], supporting [result].", cfg, num_id, last=True)

    add_section(doc, "Professional Experience", cfg)
    add_entry(doc, cfg, "[ROLE TITLE] - [COMPANY]", "[Month YYYY - Month YYYY]", "[Team, customer, or product context]")
    add_bullet(doc, "Delivered [team-based capability] using [technical mechanism], contributing [personally attributable impact].", cfg, num_id)
    add_bullet(doc, "Improved [reliability, iteration speed, or customer workflow] through [specific decision or implementation].", cfg, num_id)

    add_section(doc, "Education", cfg)
    add_entry(doc, cfg, "[DEGREE] - [UNIVERSITY]", "[Graduation year]", "[Relevant focus, award, or coursework if material]")
    return doc, "product-projects-one-page.docx"


def build_timeline():
    cfg = CONFIGS["timeline"]
    doc = Document()
    set_cell_free_document_properties(doc, cfg)
    num_id = create_bullet_num_id(doc, left_twips=2050, hanging_twips=150)
    add_banded_header(doc, cfg, "[BACKEND / PLATFORM / DISTRIBUTED SYSTEMS ENGINEER]", fill=cfg["accent"])

    add_section(doc, "Profile", cfg, rule=False)
    profile = add_text(doc, "[Concise target positioning with strongest system scope, domain, and verified impact.]", cfg, after=2)
    shade_paragraph(profile, cfg["fill"])

    add_section(doc, "Experience Timeline", cfg)
    add_timeline_entry(doc, cfg, "[2023 - NOW]", "[CURRENT ROLE] - [COMPANY]", "[City, Region] | [Team and system scope]", [
        "Built [system or product] using [technical mechanism], enabling [verified engineering or customer impact].",
        "Designed [architecture/data path] to handle [constraint], improving [supported outcome].",
        "Established [reliability, evaluation, security, or cost control] that [operational effect].",
    ], num_id)
    add_timeline_entry(doc, cfg, "[2020 - 2023]", "[PREVIOUS ROLE] - [COMPANY]", "[City, Region] | [Team or domain]", [
        "Shipped [workflow or platform capability] across [system boundary], supporting [result].",
        "Improved [system or process] through [mechanism], resulting in [verified effect].",
    ], num_id)
    add_timeline_entry(doc, cfg, "[2018 - 2020]", "[EARLIER ROLE] - [COMPANY]", "[City, Region] | [Concise context]", [
        "Delivered [distinct contribution] and developed depth in [target-role capability].",
    ], num_id)

    add_section(doc, "Selected Work", cfg)
    add_entry(doc, cfg, "[PROJECT OR OPEN-SOURCE WORK]", "[YYYY]", "[Ownership and one-line context]", accent_left=True)
    add_bullet(doc, "Implemented [technical mechanism], demonstrating [complementary target-role signal].", cfg, create_bullet_num_id(doc))

    add_section(doc, "Skills and Education", cfg)
    add_skills(doc, cfg, [
        ("Engineering", "[Languages], [frameworks], [data], [cloud], [observability]"),
        ("Education", "[Degree], [University], [Graduation year]"),
    ])
    return doc, "timeline-date-rail-one-page.docx"


def build_sidebar():
    cfg = CONFIGS["sidebar"]
    doc = Document()
    base_section = set_cell_free_document_properties(doc, cfg)
    num_id = create_bullet_num_id(doc, left_twips=250, hanging_twips=130)
    add_banded_header(doc, cfg, "[SOFTWARE / AI / PRODUCT ENGINEER]", fill=cfg["accent"])

    column_section = doc.add_section(WD_SECTION.CONTINUOUS)
    column_section.top_margin = base_section.top_margin
    column_section.bottom_margin = base_section.bottom_margin
    column_section.left_margin = base_section.left_margin
    column_section.right_margin = base_section.right_margin
    column_section.header_distance = base_section.header_distance
    column_section.footer_distance = base_section.footer_distance
    set_columns(column_section, left_twips=2750, gap_twips=430, right_twips=7476)

    add_section(doc, "Profile", cfg, rule=False)
    left_profile = add_text(doc, "[Two short sentences describing target role, strongest ownership, and domain.]", cfg, size=8.9, after=4)
    shade_paragraph(left_profile, cfg["fill"])

    add_section(doc, "Core Skills", cfg, rule=False)
    add_skills(doc, cfg, [
        ("Build", "[Languages], [frameworks]"),
        ("Systems", "[Backend], [data], [cloud]"),
        ("AI/ML", "[Models], [agents], [evaluation]"),
    ])

    add_section(doc, "Domains", cfg, rule=False)
    add_text(doc, "[Domain 1]  |  [Domain 2]\n[Domain 3]  |  [Domain 4]", cfg, size=8.9, after=4)

    add_section(doc, "Education", cfg, rule=False)
    add_text(doc, "[DEGREE]\n[University]\n[Graduation year]", cfg, size=8.9, after=4)

    add_section(doc, "Links", cfg, rule=False)
    add_text(doc, "[Portfolio]\n[GitHub]\n[Selected publication or product]", cfg, size=8.9, after=2)

    column_break = doc.add_paragraph()
    column_break.add_run().add_break(WD_BREAK.COLUMN)

    add_section(doc, "Professional Experience", cfg)
    add_entry(doc, cfg, "[ROLE] - [COMPANY]", "[2023 - Present]", "[Team or product scope]", accent_left=True, width=4.95)
    add_bullet(doc, "Built [system/product] with [mechanism], enabling [verified outcome].", cfg, num_id)
    add_bullet(doc, "Designed [architecture/evaluation] for [constraint], improving [effect].", cfg, num_id)
    add_bullet(doc, "Established [reliability/security/cost control] that [operational result].", cfg, num_id)
    add_entry(doc, cfg, "[PREVIOUS ROLE] - [COMPANY]", "[2020 - 2023]", "[Team or domain]", width=4.95)
    add_bullet(doc, "Shipped [workflow or platform capability] across [boundary], supporting [result].", cfg, num_id)
    add_bullet(doc, "Improved [system/process] through [mechanism], resulting in [verified effect].", cfg, num_id)

    add_section(doc, "Selected Work", cfg)
    add_entry(doc, cfg, "[PRODUCT / PROJECT]", "[YYYY]", "[Ownership and one-line context]", accent_left=True, width=4.95)
    add_bullet(doc, "Created [distinct artifact] with [technical mechanism], demonstrating [target capability].", cfg, num_id)
    add_entry(doc, cfg, "[SECOND PROJECT]", "[YYYY]", "[Complementary signal]", width=4.95)
    add_bullet(doc, "Validated [approach] through [tests, traces, users, or evaluation], supporting [result].", cfg, num_id)
    return doc, "modern-sidebar-two-column.docx"


def build_research():
    cfg = CONFIGS["research"]
    doc = Document()
    set_cell_free_document_properties(doc, cfg)
    num_id = create_bullet_num_id(doc)
    add_header_block(doc, cfg, alignment="left", subtitle="[AI/ML RESEARCH ENGINEER OR APPLIED SCIENTIST]")

    add_section(doc, "Research Profile", cfg)
    add_text(doc, "[Research or applied-ML focus, strongest methods, domain, and evidence of implementation or evaluation.]", cfg, after=2)

    add_section(doc, "Research and ML Experience", cfg)
    add_entry(doc, cfg, "[ROLE / LAB / RESEARCH GROUP]", "[Month YYYY - Present]", "[Institution or company] | [Research area]", accent_left=True)
    add_bullet(doc, "Developed [model, dataset, or system] using [method], evaluated with [metrics/baselines] to answer [research or product question].", cfg, num_id)
    add_bullet(doc, "Built [experiment or evaluation pipeline] from [data/traces], enabling [ablation, comparison, diagnosis, or release decision].", cfg, num_id)
    add_bullet(doc, "Implemented [serving, training, or data mechanism] under [latency, cost, scale, privacy, or hardware constraint].", cfg, num_id)
    add_entry(doc, cfg, "[SECOND ROLE / PROJECT]", "[Month YYYY - Month YYYY]", "[Institution or context] | [Distinct method or domain]")
    add_bullet(doc, "Investigated [problem] through [methodology], producing [verified finding, artifact, or system outcome].", cfg, num_id)

    add_section(doc, "Selected Publications", cfg)
    add_text(doc, "[Author list]. \"[Paper title].\" [Venue or status], [Year]. [Link or DOI if approved].", cfg, size=9.1, after=1.5)
    add_text(doc, "[Optional second publication, patent, workshop paper, or technical report.]", cfg, size=9.1, after=1.5)

    add_section(doc, "Selected Systems", cfg)
    add_entry(doc, cfg, "[SYSTEM OR OPEN-SOURCE PROJECT]", "[YYYY]", "[Role and one-line context]")
    add_bullet(doc, "Built [system contribution] with [mechanism], demonstrating [research-to-production or target-role relevance].", cfg, num_id)

    add_section(doc, "Technical Skills", cfg)
    add_skills(doc, cfg, [
        ("Methods", "[Modeling], [evaluation], [statistics], [data/experimentation]"),
        ("Engineering", "[Languages], [ML frameworks], [data systems], [deployment tools]"),
    ])

    add_section(doc, "Education", cfg)
    add_entry(doc, cfg, "[DEGREE] - [UNIVERSITY]", "[Graduation year]", "[Thesis, advisor, honors, or relevant coursework]")
    return doc, "research-ai-one-page.docx"


def build_senior():
    cfg = CONFIGS["senior"]
    doc = Document()
    section = set_cell_free_document_properties(doc, cfg)
    num_id = create_bullet_num_id(doc, left_twips=300, hanging_twips=150)
    header = section.header.paragraphs[0]
    header.paragraph_format.space_after = Pt(0)
    set_run_font(header.add_run("[CANDIDATE NAME]  |  [TARGET STAFF+ ROLE]"), cfg, size=8.5, bold=True, color=cfg["muted"])
    footer = section.footer.paragraphs[0]
    add_page_field(footer)
    add_header_block(doc, cfg, alignment="left", subtitle="[STAFF / PRINCIPAL ENGINEER | TECHNICAL LEADER]")

    add_section(doc, "Executive Profile", cfg)
    add_text(doc, "[Three concise lines covering years and scope, architecture or organizational influence, strongest domains, and verified outcomes.]", cfg, after=3)

    add_section(doc, "Core Strengths", cfg)
    add_skills(doc, cfg, [
        ("Technical Leadership", "[architecture], [platform strategy], [cross-team execution], [mentoring]"),
        ("Systems", "[distributed systems], [AI/ML], [data], [reliability], [security], [cost]"),
    ])

    add_section(doc, "Professional Experience", cfg)
    add_entry(doc, cfg, "[CURRENT SENIOR ROLE] - [COMPANY]", "[Month YYYY - Present]", "[City, Region] | [Organization, platform, or product scope]", accent_left=True)
    add_bullet(doc, "Set technical direction for [platform/product scope], aligning [teams or stakeholders] around [architecture or operating model].", cfg, num_id)
    add_bullet(doc, "Architected [critical system] using [mechanisms], handling [scale, reliability, security, or cost constraint] to [verified result].", cfg, num_id)
    add_bullet(doc, "Led delivery of [cross-team initiative] from [ambiguous problem] through [rollout/operations], enabling [customer or organizational outcome].", cfg, num_id)
    add_bullet(doc, "Established [engineering standard, evaluation, observability, or review process] adopted by [supported scope].", cfg, num_id)
    add_entry(doc, cfg, "[PREVIOUS ROLE] - [COMPANY]", "[Month YYYY - Month YYYY]", "[Team and system scope]")
    add_bullet(doc, "Designed [system or platform] with [technical mechanism], improving [verified performance or operational outcome].", cfg, num_id)
    add_bullet(doc, "Influenced [roadmap, architecture, or engineering practice] across [supported teams or products].", cfg, num_id)

    page_break = doc.add_paragraph()
    page_break.add_run().add_break(WD_BREAK.PAGE)

    add_section(doc, "Professional Experience - Continued", cfg)
    add_entry(doc, cfg, "[EARLIER ROLE] - [COMPANY]", "[Month YYYY - Month YYYY]", "[Team, domain, and responsibility boundary]")
    add_bullet(doc, "Built [foundational service or workflow] with [mechanism], supporting [verified scale or capability].", cfg, num_id)
    add_bullet(doc, "Improved [delivery, reliability, or developer experience] through [specific implementation or standard].", cfg, num_id)
    add_entry(doc, cfg, "[EARLIER ROLE] - [COMPANY]", "[Month YYYY - Month YYYY]", "[Team or domain]")
    add_bullet(doc, "Delivered [distinct achievement] and developed depth in [relevant capability].", cfg, num_id)

    add_section(doc, "Selected Architecture and Products", cfg)
    add_entry(doc, cfg, "[SYSTEM / PRODUCT / OPEN-SOURCE PROJECT]", "[YYYY - YYYY]", "[Ownership label and context]", accent_left=True)
    add_bullet(doc, "Created [architecture, framework, or product] with [mechanisms], enabling [distinct strategic or engineering outcome].", cfg, num_id)
    add_entry(doc, cfg, "[SECOND SYSTEM OR INITIATIVE]", "[YYYY]", "[Why this adds a complementary signal]")
    add_bullet(doc, "Established [reusable capability] that addressed [constraint] across [supported scope].", cfg, num_id)

    add_section(doc, "Technical Skills", cfg)
    add_skills(doc, cfg, [
        ("Architecture", "[distributed systems], [platforms], [data], [AI/ML], [security/reliability]"),
        ("Languages and Tools", "[languages], [frameworks], [cloud], [databases], [observability]"),
    ])

    add_section(doc, "Education and Selected Credentials", cfg)
    add_entry(doc, cfg, "[DEGREE] - [UNIVERSITY]", "[Graduation year]", "[Relevant credential, publication, patent, or professional recognition]")
    return doc, "senior-engineer-two-page.docx"


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    builders = (build_classic, build_timeline, build_research, build_product, build_sidebar, build_senior)
    for builder in builders:
        doc, filename = builder()
        doc.save(OUTPUT_DIR / filename)
        print(OUTPUT_DIR / filename)


if __name__ == "__main__":
    main()
