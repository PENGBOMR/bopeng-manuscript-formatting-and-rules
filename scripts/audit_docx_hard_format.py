#!/usr/bin/env python3
"""Zero-dependency OOXML hard-format & manuscript structure auditor.

Supports:
1. DOCX hard formatting checks (typography, page setup, Heading 1 / Heading 2,
   captions, three-line table borders 1 pt / 0.75 pt / no vertical rules / no body
   rules / no shading, repeated blank paragraphs, broken unit exponents, hyphen
   ranges, collapsed equation text, placeholders, revision/comment state).
2. Full manuscript structure & rhythm checks on DOCX, Markdown (.md), or plain
   text (.txt): IMRaD + independent Conclusions completeness, net body word count
   (target 6,500-7,500 words excluding References/captions/tables), Results
   subsection cap (<=500 words), Discussion subsection balance (<=850 words) and
   anti-AI uniform paragraph-length detection, short-fragment ban (<80 EN words /
   <100 ZH chars), English contraction ban, and Chinese number-unit spacing check.
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any

W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
W = f"{{{W_NS}}}"

CONTRACTION_RE = re.compile(
    r"\b(?:don['’]t|doesn['’]t|didn['’]t|isn['’]t|aren['’]t|wasn['’]t|weren['’]t|"
    r"won['’]t|wouldn['’]t|can['’]t|couldn['’]t|shouldn['’]t|haven['’]t|hasn['’]t|"
    r"hadn['’]t|it['’]s|that['’]s|there['’]s|we['’]re|they['’]re|you['’]re|"
    r"we['’]ve|they['’]ve|it['’]ll|we['’]ll)\b",
    re.IGNORECASE,
)
ZH_SPACE_BEFORE_NUM_RE = re.compile(r"[\u4e00-\u9fff][ \t]+\d")
ZH_MISSING_UNIT_SPACE_RE = re.compile(
    r"(?:(?<![A-Za-z0-9_])\d+(?:\.\d+)?(?:kg|mg|μg|ug|cm|mm|km|ha|Pg|Tg|Mg|Gg|yr|°C|℃|%|‰)(?![A-Za-z0-9_])"
    r"|(?<=[\u4e00-\u9fff])\d+(?:\.\d+)?(?:m|g|s|h|d)(?=[\u4e00-\u9fff，。、；：）\s]|$))"
)
BROKEN_UNIT_RE = re.compile(r"\b(?:m|kg|cm|ha|g|mg|s|L|d|yr)(?:-[1-3]|−[1-3]|\s+[¹²³]⁻)\b")
COLLAPSED_EQ_RE = re.compile(
    r"\b(?:where[A-Z]{2,4}(?:is)?|Mdis|andVis|X[TC]is|SDpis)\b"
)
PLACEHOLDER_RE = re.compile(
    r"(?:\b(?:TBD|TODO|XXXXX)\b|\[(?:AUTHOR|AFFILIATION|ORCID|DATA AVAILABILITY|CONFLICT OF INTEREST|TO COMPLETE|TO CONFIRM|\s*)\])"
)
HYPHEN_RANGE_RE = re.compile(
    r"\b(?:\d{1,3}-\d{1,3}\s*(?:cm|mm|m|km|d|°C|%)|(?:19|20)\d{2}-(?:19|20)\d{2})\b"
)

SECTION_TARGETS_EN_IMRAD: dict[str, tuple[int, int]] = {
    "abstract": (180, 260),
    "introduction": (800, 1100),
    "methods": (1500, 2050),
    "results": (800, 1300),
    "discussion": (2300, 3100),
    "conclusions": (150, 260),
}

INTERNAL_UNDERSCORE_RE = re.compile(r"\b[A-Za-z][A-Za-z0-9]*_[A-Za-z0-9_]+\b")
INTERNAL_CODE_RE = re.compile(
    r"\b(?:Option\s?[A-Z0-9]|Scheme\s?\d+|Case[_-]?\d+|Run[_-]?\d+|"
    r"Model[_-]?(?:[A-Z]\b|\d+\b)|[MS]\d+\s*/\s*[MS]\d+|v0\d+)\b"
)
ACRONYM_TOKEN_RE = re.compile(r"\b[A-Z]{2,6}\b")
ACRONYM_WHITELIST = {"FIG", "SI", "SD", "SE", "CI", "USA", "UK", "EU", "DNA", "RNA", "PCR", "GIS", "ANOVA", "AIC", "BIC"}
DATA_NUMBER_RE = re.compile(r"(?<![A-Za-z0-9_])[-−+]?\d+(?:\.\d+)?(?:[–-]\d+(?:\.\d+)?)?(?:\s*%)?(?![A-Za-z0-9_])")
POINTER_STRIP_RE = re.compile(
    r"\b(?:Fig\.?|Figure|Table|Eq\.?|Equation|Section|Appendix|Step|Layer)\s*S?\d+(?:\.\d+)?[a-z]?\b",
    re.IGNORECASE,
)
CHEM_STRIP_RE = re.compile(r"\b(?:CO2|CH4|N2O|NO3|NH4|SO4|PO4|O2|H2O|C3|C4|PM2\.5|PM10|SSP\d-\d\.\d|RCP\d\.\d)\b")
YEAR_RE = re.compile(r"^(?:19|20)\d{2}(?:[–-](?:19|20)\d{2})?$")


def w_attr(elem: ET.Element | None, name: str) -> str | None:
    if elem is None:
        return None
    return elem.attrib.get(f"{W}{name}")


def load_xml(zf: zipfile.ZipFile, name: str) -> ET.Element | None:
    if name not in zf.namelist():
        return None
    return ET.fromstring(zf.read(name))


def parse_rpr(rpr: ET.Element | None) -> dict[str, Any]:
    out: dict[str, Any] = {}
    if rpr is None:
        return out
    rfonts = rpr.find(f"{W}rFonts")
    if rfonts is not None:
        for attr in ("ascii", "hAnsi", "cs"):
            val = w_attr(rfonts, attr)
            if val:
                out["font"] = val
                break
    sz = rpr.find(f"{W}sz")
    if sz is not None and w_attr(sz, "val"):
        try:
            out["size_pt"] = int(w_attr(sz, "val") or "0") / 2.0
        except ValueError:
            pass
    color = rpr.find(f"{W}color")
    if color is not None and w_attr(color, "val"):
        out["color"] = (w_attr(color, "val") or "").upper()
    b = rpr.find(f"{W}b")
    if b is not None:
        v = (w_attr(b, "val") or "1").lower()
        out["bold"] = v not in ("0", "false", "off")
    i = rpr.find(f"{W}i")
    if i is not None:
        v = (w_attr(i, "val") or "1").lower()
        out["italic"] = v not in ("0", "false", "off")
    return out


def parse_ppr(ppr: ET.Element | None) -> dict[str, Any]:
    out: dict[str, Any] = {}
    if ppr is None:
        return out
    pstyle = ppr.find(f"{W}pStyle")
    if pstyle is not None and w_attr(pstyle, "val"):
        out["style"] = w_attr(pstyle, "val")
    spacing = ppr.find(f"{W}spacing")
    if spacing is not None:
        for key in ("before", "after", "line"):
            val = w_attr(spacing, key)
            if val is not None:
                try:
                    out[f"spacing_{key}"] = int(val)
                except ValueError:
                    pass
        lr = w_attr(spacing, "lineRule")
        if lr:
            out["line_rule"] = lr
    ind = ppr.find(f"{W}ind")
    if ind is not None:
        for key in ("firstLine", "hanging", "left"):
            val = w_attr(ind, key)
            if val is not None:
                try:
                    out[f"ind_{key}"] = int(val)
                except ValueError:
                    pass
    jc = ppr.find(f"{W}jc")
    if jc is not None and w_attr(jc, "val"):
        out["jc"] = w_attr(jc, "val")
    shd = ppr.find(f"{W}shd")
    if shd is not None:
        fill = (w_attr(shd, "fill") or "").upper()
        if fill and fill not in ("AUTO", "FFFFFF"):
            out["shading"] = fill
    return out


def parse_styles(styles_xml: ET.Element | None) -> tuple[dict[str, Any], dict[str, Any], dict[str, dict[str, Any]]]:
    default_rpr: dict[str, Any] = {}
    default_ppr: dict[str, Any] = {}
    raw_styles: dict[str, dict[str, Any]] = {}
    if styles_xml is None:
        return default_rpr, default_ppr, raw_styles

    doc_defaults = styles_xml.find(f"{W}docDefaults")
    if doc_defaults is not None:
        rdef = doc_defaults.find(f"{W}rPrDefault/{W}rPr")
        pdef = doc_defaults.find(f"{W}pPrDefault/{W}pPr")
        default_rpr = parse_rpr(rdef)
        default_ppr = parse_ppr(pdef)

    for st in styles_xml.findall(f"{W}style"):
        sid = w_attr(st, "styleId")
        if not sid:
            continue
        name_el = st.find(f"{W}name")
        based_el = st.find(f"{W}basedOn")
        raw_styles[sid] = {
            "name": w_attr(name_el, "val") or sid,
            "type": w_attr(st, "type") or "",
            "basedOn": w_attr(based_el, "val"),
            "rpr": parse_rpr(st.find(f"{W}rPr")),
            "ppr": parse_ppr(st.find(f"{W}pPr")),
        }
    return default_rpr, default_ppr, raw_styles


def resolve_style(
    style_id: str | None,
    raw_styles: dict[str, dict[str, Any]],
    default_rpr: dict[str, Any],
    default_ppr: dict[str, Any],
) -> tuple[dict[str, Any], dict[str, Any], str]:
    chain: list[dict[str, Any]] = []
    seen: set[str] = set()
    cur = style_id
    while cur and cur in raw_styles and cur not in seen:
        seen.add(cur)
        chain.append(raw_styles[cur])
        cur = raw_styles[cur].get("basedOn")
    rpr = dict(default_rpr)
    ppr = dict(default_ppr)
    for st in reversed(chain):
        rpr.update(st["rpr"])
        ppr.update(st["ppr"])
    sname = raw_styles[style_id]["name"] if style_id and style_id in raw_styles else (style_id or "Normal")
    return rpr, ppr, sname


def extract_paragraph_text(p: ET.Element) -> str:
    chunks: list[str] = []
    for node in p.iter():
        if node.tag == f"{W}t" and node.text:
            chunks.append(node.text)
        elif node.tag == f"{W}tab":
            chunks.append("\t")
    return "".join(chunks)


def is_heading(style_name: str, text: str) -> int:
    s = style_name.lower()
    if s in ("heading 1", "heading1", "标题 1"):
        return 1
    if s in ("heading 2", "heading2", "标题 2"):
        return 2
    if s in ("heading 3", "heading3", "标题 3"):
        return 3
    t = text.strip()
    if re.match(r"^\d+\.\d+\.\d+\.?\s+\S+", t) and len(t) <= 110:
        return 3
    if re.match(r"^\d+\.\d+\.?\s+\S+", t) and len(t) <= 120:
        return 2
    if re.match(r"^\d+\.?\s+[A-Z\u4e00-\u9fff][A-Za-z\u4e00-\u9fff\s\-–&]+$", t) and len(t) <= 80:
        return 1
    if re.match(
        r"^(?:Abstract|Introduction|Materials?\s+and\s+methods?|Methods?|Results?|Discussion|"
        r"Conclusions?|References?|Acknowledgements?|Acknowledgments?|Declarations?|Highlights|"
        r"Abbreviations|摘要|引言|前言|材料与方法|方法|结果|讨论|结论|参考文献|致谢)\.?$",
        t,
        re.IGNORECASE,
    ):
        return 1
    return 0


def is_caption(style_name: str, text: str) -> str | None:
    t = text.strip()
    if re.match(r"^(?:Fig\.|Figure|图)\s*\d+", t):
        return "figure_caption"
    if re.match(r"^(?:Table|表)\s*\d+", t):
        return "table_caption"
    if "caption" in style_name.lower():
        return "caption"
    return None


def border_info(el: ET.Element | None) -> tuple[str, int]:
    if el is None:
        return ("none", 0)
    val = (w_attr(el, "val") or "none").lower()
    sz_str = w_attr(el, "sz") or "0"
    try:
        sz = int(sz_str)
    except ValueError:
        sz = 0
    return (val, sz)


def classify_top_section(heading_text: str) -> str | None:
    clean = re.sub(r"^#+\s*", "", heading_text.strip())
    clean = re.sub(r"^\d+\.?\s*", "", clean).strip().rstrip(".:：").lower()
    if clean in ("abstract", "summary", "摘要"):
        return "abstract"
    if clean in ("introduction", "intro", "引言", "前言"):
        return "introduction"
    if clean in ("methods", "method", "materials and methods", "material and methods", "methodology", "方法", "材料与方法", "数据与方法"):
        return "methods"
    if clean in ("results", "result", "results and analysis", "结果", "结果与分析"):
        return "results"
    if clean in ("discussion", "discussions", "讨论"):
        return "discussion"
    if clean in ("conclusion", "conclusions", "concluding remarks", "结论"):
        return "conclusions"
    if any(
        clean.startswith(prefix)
        for prefix in (
            "reference",
            "acknowledg",
            "declaration",
            "funding",
            "author contribution",
            "data availability",
            "code availability",
            "competing interest",
            "conflict of interest",
            "ethics",
            "supplementary",
            "figure caption",
            "table caption",
            "tables",
            "figures",
            "参考文献",
            "致谢",
            "利益冲突",
            "数据可用性",
        )
    ):
        return "stop"
    return None


def detect_language(paragraphs: list[str], forced: str = "auto") -> str:
    if forced in ("en", "zh"):
        return forced
    sample = " ".join(paragraphs)
    cjk = len(re.findall(r"[\u4e00-\u9fff]", sample))
    latin = len(re.findall(r"[A-Za-z]", sample))
    if cjk > 0 and cjk / max(1, cjk + latin) >= 0.25:
        return "zh"
    return "en"


def count_units(text: str, lang: str) -> int:
    if lang == "zh":
        cjk = len(re.findall(r"[\u4e00-\u9fff]", text))
        latin_nums = len(re.findall(r"[A-Za-z0-9]+(?:[./\-][A-Za-z0-9]+)*", text))
        return cjk + latin_nums
    return len(re.findall(r"[A-Za-z0-9]+(?:[-’'][A-Za-z0-9]+)*", text))


def _is_non_prose_line(text: str) -> bool:
    t = text.strip()
    if not t:
        return True
    if re.match(r"^(?:Keywords?|Key\s+words?|关键词)\s*[:：]", t, re.IGNORECASE):
        return True
    if re.match(r"^(?:where|式中)\b", t, re.IGNORECASE) and len(t) < 260:
        return True
    if re.match(r"^(?:Fig\.|Figure|Table|图|表)\s*\d+", t):
        return True
    if "=" in t and len(re.findall(r"[A-Za-z\u4e00-\u9fff]{3,}", t)) <= 4:
        return True
    return False


def audit_structure_and_language(
    items: list[dict[str, Any]],
    mode: str = "imrad",
    lang_opt: str = "auto",
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Audit section architecture, word-count balance, Discussion paragraph rhythm,
    short fragments, English contractions, and Chinese number-unit spacing.
    """
    findings: list[dict[str, Any]] = []
    prose_samples = [it["text"] for it in items if it["heading_level"] == 0 and not it.get("caption_kind")]
    lang = detect_language(prose_samples, lang_opt)

    sections: dict[str, dict[str, Any]] = {}
    current_sec: str | None = None
    current_sub: str | None = None
    stopped = False

    contraction_hits: list[tuple[str, str]] = []
    zh_space_before_hits: list[tuple[str, str]] = []
    zh_missing_unit_hits: list[tuple[str, str]] = []
    underscore_code_hits: list[tuple[str, str]] = []
    internal_code_hits: list[tuple[str, str]] = []
    results_num_overload_hits: list[tuple[str, int, str]] = []
    results_acronym_hits: list[tuple[str, list[str]]] = []
    results_sentence_num_counts: list[int] = []

    def _split_sentences(txt: str) -> list[str]:
        parts = re.split(r"(?<=[.!?。！？])\s+", txt.strip())
        return [s.strip() for s in parts if len(s.strip()) >= 12]

    def _count_data_numbers(sent: str) -> int:
        cleaned = POINTER_STRIP_RE.sub(" ", sent)
        cleaned = CHEM_STRIP_RE.sub(" ", cleaned)
        # Drop parenthetical citations like (Smith et al., 2020)
        cleaned = re.sub(r"\([^)]*(?:19|20)\d{2}[^)]*\)", " ", cleaned)
        nums = [m.group(0).strip().rstrip("%") for m in DATA_NUMBER_RE.finditer(cleaned)]
        return sum(1 for n in nums if not YEAR_RE.match(n.lstrip("-−+")))

    for it in items:
        text = it["text"].strip()
        if not text:
            continue
        loc = it["location"]
        h_level = it["heading_level"]
        cap_kind = it.get("caption_kind")

        if h_level >= 1:
            sec_tag = classify_top_section(text)
            if sec_tag == "stop":
                stopped = True
                current_sec = None
                current_sub = None
                continue
            if sec_tag is not None:
                stopped = False
                current_sec = sec_tag
                current_sub = None
                sections.setdefault(
                    sec_tag,
                    {
                        "heading": text,
                        "paragraphs": [],
                        "subsections": {},
                    },
                )
                continue
            if not stopped and current_sec is not None and h_level in (2, 3):
                # Also catch internal codes inside subheadings
                m_u = INTERNAL_UNDERSCORE_RE.search(text)
                if m_u:
                    underscore_code_hits.append((loc, m_u.group(0)))
                m_c = INTERNAL_CODE_RE.search(text)
                if m_c:
                    internal_code_hits.append((loc, m_c.group(0)))
                if h_level == 2 or current_sub is None:
                    current_sub = text
                    sections[current_sec]["subsections"].setdefault(current_sub, [])
                continue

        if stopped or cap_kind or current_sec is None:
            continue

        # Language hygiene checks on active manuscript body prose (excluding References)
        if lang == "en":
            m_con = CONTRACTION_RE.search(text)
            if m_con:
                contraction_hits.append((loc, m_con.group(0)))
        if re.search(r"[\u4e00-\u9fff]", text):
            m_before = ZH_SPACE_BEFORE_NUM_RE.search(text)
            if m_before:
                zh_space_before_hits.append((loc, m_before.group(0)))
            m_unit = ZH_MISSING_UNIT_SPACE_RE.search(text)
            if m_unit:
                zh_missing_unit_hits.append((loc, m_unit.group(0)))

        if _is_non_prose_line(text):
            continue

        # Zero internal code identifiers / underscore strings across body prose
        m_u = INTERNAL_UNDERSCORE_RE.search(text)
        if m_u:
            underscore_code_hits.append((loc, m_u.group(0)))
        m_c = INTERNAL_CODE_RE.search(text)
        if m_c:
            internal_code_hits.append((loc, m_c.group(0)))

        # Results-specific anti-overload checks (numbers & stacked acronyms)
        if current_sec == "results":
            for sent in _split_sentences(text):
                n_cnt = _count_data_numbers(sent)
                results_sentence_num_counts.append(n_cnt)
                if n_cnt >= 4:
                    results_num_overload_hits.append((loc, n_cnt, sent[:80]))
                acrs = sorted(
                    {tok for tok in ACRONYM_TOKEN_RE.findall(sent) if tok not in ACRONYM_WHITELIST}
                )
                if len(acrs) >= 5:
                    results_acronym_hits.append((loc, acrs))

        wc = count_units(text, lang)
        p_rec = {"location": loc, "words": wc, "preview": text[:60]}
        sections[current_sec]["paragraphs"].append(p_rec)
        if current_sub is not None:
            sections[current_sec]["subsections"][current_sub].append(p_rec)

    # Summarize section & subsection metrics
    section_summary: dict[str, Any] = {}
    total_net_words = 0
    for sec_name in ("abstract", "introduction", "methods", "results", "discussion", "conclusions"):
        if sec_name not in sections:
            continue
        sec_data = sections[sec_name]
        sec_words = sum(p["words"] for p in sec_data["paragraphs"])
        total_net_words += sec_words
        sub_summary = {
            sub_title: {
                "paragraphs": len(plist),
                "words": sum(p["words"] for p in plist),
                "paragraph_words": [p["words"] for p in plist],
            }
            for sub_title, plist in sec_data["subsections"].items()
        }
        section_summary[sec_name] = {
            "paragraphs": len(sec_data["paragraphs"]),
            "words": sec_words,
            "subsection_count": len(sec_data["subsections"]),
            "subsections": sub_summary,
        }

    # Contraction & Chinese spacing findings
    for loc, tok in contraction_hits[:20]:
        findings.append({
            "severity": "FAIL",
            "rule": "no_english_contractions",
            "location": loc,
            "detail": f"Forbidden English contraction '{tok}' in academic prose; write full form.",
        })
    for loc, tok in zh_space_before_hits[:20]:
        findings.append({
            "severity": "WARN",
            "rule": "zh_no_space_before_number",
            "location": loc,
            "detail": f"Remove space between Chinese text and number: '{tok}'.",
        })
    for loc, tok in zh_missing_unit_hits[:20]:
        findings.append({
            "severity": "WARN",
            "rule": "zh_space_between_number_and_unit",
            "location": loc,
            "detail": f"Insert one half-width space between number and unit: '{tok}'.",
        })
    for loc, tok in underscore_code_hits[:20]:
        findings.append({
            "severity": "FAIL",
            "rule": "no_internal_code_underscores",
            "location": loc,
            "detail": f"Forbidden underscore identifier or fake subscript '{tok}' in manuscript prose/heading; replace with plain physical name.",
        })
    for loc, tok in internal_code_hits[:20]:
        findings.append({
            "severity": "FAIL",
            "rule": "no_internal_model_codes",
            "location": loc,
            "detail": f"Forbidden internal model/scenario code '{tok}'; translate to plain scientific description.",
        })
    for loc, n_cnt, preview in results_num_overload_hits[:15]:
        findings.append({
            "severity": "WARN",
            "rule": "results_sentence_number_overload",
            "location": f"{loc} (results)",
            "detail": f"Sentence packs {n_cnt} data numbers (>=4 cap); keep <=3 anchor numbers and move breakdowns to Tables/Figures/SI: '{preview}...'",
        })
    if len(results_sentence_num_counts) >= 4:
        avg_nums = sum(results_sentence_num_counts) / len(results_sentence_num_counts)
        if avg_nums > 1.2:
            findings.append({
                "severity": "WARN",
                "rule": "results_excessive_numeric_density",
                "location": "3. Results",
                "detail": f"Results averages {avg_nums:.2f} data numbers per sentence (> 1.2 limit); summarize trends and offload detailed numbers to Tables/SI.",
            })
    for loc, acrs in results_acronym_hits[:15]:
        findings.append({
            "severity": "WARN",
            "rule": "results_acronym_overload",
            "location": f"{loc} (results)",
            "detail": f"Sentence stacks {len(acrs)} uppercase abbreviations {acrs}; avoid letter-soup in Results prose.",
        })

    # Short-fragment check across Intro / Results / Discussion / Conclusions
    frag_floor = 100 if lang == "zh" else 80
    for sec_name in ("introduction", "results", "discussion"):
        if sec_name not in sections:
            continue
        for p_rec in sections[sec_name]["paragraphs"]:
            if p_rec["words"] < frag_floor:
                findings.append({
                    "severity": "WARN",
                    "rule": "short_fragment_paragraph",
                    "location": f"{p_rec['location']} ({sec_name})",
                    "detail": f"Paragraph has only {p_rec['words']} {'chars/tokens' if lang == 'zh' else 'words'} (< {frag_floor} floor); merge or expand.",
                })

    # Full manuscript checks (only when >=4 core sections are present)
    core_present = sum(1 for k in ("introduction", "methods", "results", "discussion") if k in sections)
    is_full_manuscript = core_present >= 4 or (core_present >= 3 and "conclusions" in sections)

    if is_full_manuscript:
        if mode == "imrad":
            if "conclusions" not in sections:
                findings.append({
                    "severity": "FAIL",
                    "rule": "missing_conclusions_section",
                    "location": "structure",
                    "detail": "IMRaD manuscript is missing an independent '5. Conclusions' section.",
                })
            if lang == "en":
                if total_net_words < 6000 or total_net_words > 8000:
                    findings.append({
                        "severity": "FAIL",
                        "rule": "net_body_word_count_budget",
                        "location": "structure",
                        "detail": f"Net body word count (excluding References) is {total_net_words} words; target is 6,500-7,500 (hard band 6,000-8,000).",
                    })
                elif total_net_words < 6500 or total_net_words > 7500:
                    findings.append({
                        "severity": "WARN",
                        "rule": "net_body_word_count_budget",
                        "location": "structure",
                        "detail": f"Net body word count is {total_net_words} words; slightly outside preferred 6,500-7,500 target.",
                    })
        elif mode == "nature" and lang == "en":
            main_text_words = sum(
                section_summary[k]["words"]
                for k in ("introduction", "results", "discussion")
                if k in section_summary
            )
            if main_text_words > 5200:
                findings.append({
                    "severity": "WARN",
                    "rule": "nature_main_text_budget",
                    "location": "structure",
                    "detail": f"Nature Main Text (Intro+Results+Discussion) is {main_text_words} words (typically 3,000-3,500, or ~5,000 for Nature Communications).",
                })

    # Results subsection checks (3.1, 3.2, ...)
    if "results" in section_summary:
        for sub_title, sub_info in section_summary["results"]["subsections"].items():
            sw = sub_info["words"]
            pw = sub_info["paragraph_words"]
            if len(pw) >= 3:
                findings.append({
                    "severity": "WARN",
                    "rule": "results_subsection_too_many_paragraphs",
                    "location": sub_title,
                    "detail": f"Results subsection has {len(pw)} paragraphs; default to 1 compact paragraph (split into 2 only when strictly necessary).",
                })
            if lang == "en":
                if sw > 420:
                    findings.append({
                        "severity": "FAIL",
                        "rule": "results_subsection_over_cap",
                        "location": sub_title,
                        "detail": f"Results subsection has {sw} words (> 420 hard cap; target 180-350 words in 1 paragraph, max 2).",
                    })
                elif sw > 350:
                    findings.append({
                        "severity": "WARN",
                        "rule": "results_subsection_near_cap",
                        "location": sub_title,
                        "detail": f"Results subsection has {sw} words (target 180-350; keep Results concise).",
                    })
                elif 0 < sw < 120:
                    findings.append({
                        "severity": "WARN",
                        "rule": "results_subsection_too_short",
                        "location": sub_title,
                        "detail": f"Results subsection has only {sw} words (< 120); check if core pattern/statistics are missing.",
                    })

    # Discussion subsection balance & anti-AI uniform paragraph-length checks (4.1, 4.2, ...)
    if "discussion" in section_summary:
        disc_subs = section_summary["discussion"]["subsections"]
        disc_word_list: list[int] = []
        for sub_title, sub_info in disc_subs.items():
            sw = sub_info["words"]
            pw = sub_info["paragraph_words"]
            disc_word_list.append(sw)

            if lang == "en" and sw > 850:
                findings.append({
                    "severity": "FAIL",
                    "rule": "discussion_subsection_over_cap",
                    "location": sub_title,
                    "detail": f"Discussion subsection has {sw} words (> 850 cap; keep core subsections 600-750 and secondary 380-520).",
                })
            if len(pw) >= 5:
                findings.append({
                    "severity": "WARN",
                    "rule": "discussion_over_fragmented",
                    "location": sub_title,
                    "detail": f"Discussion subsection is split into {len(pw)} paragraphs; prefer 2-3 fuller paragraphs.",
                })
            if len(pw) >= 3:
                mean_w = sum(pw) / len(pw)
                if mean_w >= 60:
                    var = sum((x - mean_w) ** 2 for x in pw) / len(pw)
                    cv = math.sqrt(var) / mean_w
                    spread_ratio = (max(pw) - min(pw)) / mean_w
                    if cv < 0.14 and spread_ratio < 0.30:
                        findings.append({
                            "severity": "WARN",
                            "rule": "discussion_uniform_paragraph_lengths",
                            "location": sub_title,
                            "detail": (
                                f"Paragraph lengths {pw} are overly uniform (CV={cv:.2f}, spread={spread_ratio:.2f}), "
                                "which reads AI-generated; vary paragraph lengths naturally by argumentative weight."
                            ),
                        })

        if lang == "en" and len(disc_word_list) >= 3 and (sum(disc_word_list) / len(disc_word_list)) > 750:
            findings.append({
                "severity": "WARN",
                "rule": "discussion_top_heavy_average",
                "location": "4. Discussion",
                "detail": (
                    f"Average Discussion subsection length is {sum(disc_word_list)/len(disc_word_list):.0f} words (> 750); "
                    "differentiate core (600-750) vs secondary/limitation (380-520) subsections."
                ),
            })

    structure_report = {
        "mode": mode,
        "language": lang,
        "is_full_manuscript": is_full_manuscript,
        "total_net_body_words": total_net_words,
        "sections": section_summary,
    }
    return findings, structure_report


def audit_tables(
    body: ET.Element,
    preset: str,
    default_rpr: dict[str, Any],
    raw_styles: dict[str, dict[str, Any]],
) -> list[dict[str, Any]]:
    findings: list[dict[str, Any]] = []
    tables = body.findall(f"{W}tbl")
    for idx, tbl in enumerate(tables, 1):
        tbl_pr = tbl.find(f"{W}tblPr")
        tbl_borders = tbl_pr.find(f"{W}tblBorders") if tbl_pr is not None else None
        rows = tbl.findall(f"{W}tr")

        vertical_border_hits = 0
        inner_h_hits = 0
        shading_hits = 0
        non_tnr_cells = 0
        wrong_size_cells = 0
        colored_cells = 0

        if tbl_borders is not None:
            for side in ("left", "right", "insideV"):
                val, _ = border_info(tbl_borders.find(f"{W}{side}"))
                if val not in ("none", "nil"):
                    vertical_border_hits += 1
            ih_val, _ = border_info(tbl_borders.find(f"{W}insideH"))
            if ih_val not in ("none", "nil"):
                inner_h_hits += 1
            top_val, top_sz = border_info(tbl_borders.find(f"{W}top"))
            bot_val, bot_sz = border_info(tbl_borders.find(f"{W}bottom"))
        else:
            top_val, top_sz = ("none", 0)
            bot_val, bot_sz = ("none", 0)

        header_bottom_sizes: set[int] = set()
        first_row_top_sizes: set[int] = set()
        last_row_bottom_sizes: set[int] = set()

        for r_idx, tr in enumerate(rows):
            for tc in tr.findall(f"{W}tc"):
                tc_pr = tc.find(f"{W}tcPr")
                if tc_pr is not None:
                    shd = tc_pr.find(f"{W}shd")
                    if shd is not None:
                        fill = (w_attr(shd, "fill") or "").upper()
                        if fill and fill not in ("AUTO", "FFFFFF"):
                            shading_hits += 1
                    tc_b = tc_pr.find(f"{W}tcBorders")
                    if tc_b is not None:
                        for side in ("left", "right"):
                            v, _ = border_info(tc_b.find(f"{W}{side}"))
                            if v not in ("none", "nil"):
                                vertical_border_hits += 1
                        tv, tsz = border_info(tc_b.find(f"{W}top"))
                        bv, bsz = border_info(tc_b.find(f"{W}bottom"))
                        if r_idx == 0 and tv not in ("none", "nil"):
                            first_row_top_sizes.add(tsz)
                        if r_idx == 0 and bv not in ("none", "nil"):
                            header_bottom_sizes.add(bsz)
                        if r_idx == len(rows) - 1 and bv not in ("none", "nil"):
                            last_row_bottom_sizes.add(bsz)
                        if 0 < r_idx < len(rows) - 1 and bv not in ("none", "nil"):
                            inner_h_hits += 1

                for p in tc.findall(f"{W}p"):
                    ppr_local = parse_ppr(p.find(f"{W}pPr"))
                    srpr, _, _ = resolve_style(ppr_local.get("style"), raw_styles, default_rpr, {})
                    for r in p.findall(f"{W}r"):
                        if not "".join(t.text or "" for t in r.findall(f"{W}t")).strip():
                            continue
                        rr = dict(srpr)
                        rr.update(parse_rpr(r.find(f"{W}rPr")))
                        font = rr.get("font")
                        if font and "times new roman" not in font.lower():
                            non_tnr_cells += 1
                        col = rr.get("color")
                        if col and col not in ("AUTO", "000000"):
                            colored_cells += 1
                        sz = rr.get("size_pt")
                        if sz is not None:
                            if preset == "style_12pt" and abs(sz - 9.0) > 0.5:
                                wrong_size_cells += 1
                            elif preset == "apa7_10_5pt" and (sz > 10.5 or sz < 8.0):
                                wrong_size_cells += 1

        if vertical_border_hits:
            findings.append({
                "severity": "FAIL",
                "rule": "three_line_table_no_vertical_rules",
                "location": f"Table {idx}",
                "detail": f"Detected {vertical_border_hits} vertical border definitions; three-line tables forbid vertical rules.",
            })
        if inner_h_hits:
            findings.append({
                "severity": "FAIL",
                "rule": "three_line_table_no_internal_body_rules",
                "location": f"Table {idx}",
                "detail": f"Detected {inner_h_hits} internal horizontal body rules; three-line tables forbid body-row rules.",
            })
        if shading_hits:
            findings.append({
                "severity": "FAIL",
                "rule": "table_no_decorative_shading",
                "location": f"Table {idx}",
                "detail": f"Detected {shading_hits} shaded cells; tables must use plain white background.",
            })

        eff_top = top_sz if top_val not in ("none", "nil") else (max(first_row_top_sizes) if first_row_top_sizes else 0)
        eff_bot = bot_sz if bot_val not in ("none", "nil") else (max(last_row_bottom_sizes) if last_row_bottom_sizes else 0)
        eff_hdr = max(header_bottom_sizes) if header_bottom_sizes else 0
        if eff_top != 8 or eff_bot != 8 or (eff_hdr and eff_hdr != 6) or (len(rows) > 1 and eff_hdr == 0):
            findings.append({
                "severity": "WARN" if preset != "response_letter" else "FAIL",
                "rule": "three_line_table_border_weights",
                "location": f"Table {idx}",
                "detail": (
                    f"Measured border weights (in pt): top={eff_top/8:.2f}, header_bottom={eff_hdr/8:.2f}, "
                    f"bottom={eff_bot/8:.2f} (standard three-line benchmark: top=1.00 pt, header_bottom=0.75 pt, bottom=1.00 pt)."
                ),
            })
        if non_tnr_cells:
            findings.append({
                "severity": "FAIL",
                "rule": "table_font_times_new_roman",
                "location": f"Table {idx}",
                "detail": f"{non_tnr_cells} text runs in table are not Times New Roman.",
            })
        if colored_cells and preset != "response_letter":
            findings.append({
                "severity": "FAIL",
                "rule": "table_black_text_only",
                "location": f"Table {idx}",
                "detail": f"{colored_cells} text runs in table use non-black color.",
            })
        if wrong_size_cells:
            expected = "9 pt" if preset == "style_12pt" else "8–10.5 pt (prefer 10.5 pt)"
            findings.append({
                "severity": "WARN",
                "rule": "table_font_size",
                "location": f"Table {idx}",
                "detail": f"{wrong_size_cells} runs deviate from expected table font size ({expected}).",
            })
    return findings


def audit_plain_text(
    text_path: Path,
    mode: str = "imrad",
    lang_opt: str = "auto",
) -> dict[str, Any]:
    raw = text_path.read_text(encoding="utf-8")
    blocks = re.split(r"\r?\n\s*\r?\n", raw)
    items: list[dict[str, Any]] = []
    text_defects: list[dict[str, Any]] = []

    p_idx = 0
    for blk in blocks:
        for line in blk.splitlines():
            s = line.strip()
            if not s or s.startswith("```") or s.startswith("---"):
                continue
            p_idx += 1
            md_m = re.match(r"^(#{1,3})\s+(.+)$", s)
            if md_m:
                h_level = len(md_m.group(1))
                clean_text = md_m.group(2).strip()
            else:
                clean_text = s
                h_level = is_heading("Normal", clean_text)
            cap_kind = is_caption("Normal", clean_text)
            items.append({
                "location": f"P{p_idx}",
                "text": clean_text,
                "heading_level": h_level,
                "caption_kind": cap_kind,
            })
            for pat, rule_id, msg in [
                (BROKEN_UNIT_RE, "broken_unit_exponent", "Broken unit exponent (use true superscript or Unicode e.g. m⁻², kg⁻¹)"),
                (COLLAPSED_EQ_RE, "collapsed_equation_where_text", "Collapsed equation explanation text"),
                (PLACEHOLDER_RE, "unresolved_placeholder", "Unresolved placeholder"),
                (HYPHEN_RANGE_RE, "hyphen_used_for_numeric_range", "Hyphen used in numeric/year range (use en dash –)"),
            ]:
                m = pat.search(clean_text)
                if m:
                    text_defects.append({
                        "severity": "FAIL",
                        "rule": rule_id,
                        "location": f"P{p_idx}",
                        "detail": f"{msg}: '{m.group(0)}'",
                    })

    struct_findings, structure_report = audit_structure_and_language(items, mode=mode, lang_opt=lang_opt)
    findings = text_defects[:30] + struct_findings
    fails = sum(1 for f in findings if f["severity"] == "FAIL")
    warns = sum(1 for f in findings if f["severity"] == "WARN")
    status = "NOT READY" if fails > 0 else ("MINOR FIX" if warns > 0 else "READY")
    return {
        "file": str(text_path),
        "preset": "text_structure_only",
        "status": status,
        "fail_count": fails,
        "warn_count": warns,
        "structure": structure_report,
        "findings": findings,
    }


def audit_docx(
    docx_path: Path,
    preset: str,
    check_structure: bool = True,
    mode: str = "imrad",
    lang_opt: str = "auto",
) -> dict[str, Any]:
    findings: list[dict[str, Any]] = []
    with zipfile.ZipFile(docx_path, "r") as zf:
        doc_xml = load_xml(zf, "word/document.xml")
        if doc_xml is None:
            raise ValueError("Invalid DOCX: missing word/document.xml")
        styles_xml = load_xml(zf, "word/styles.xml")
        settings_xml = load_xml(zf, "word/settings.xml")
        comments_xml = load_xml(zf, "word/comments.xml")

    default_rpr, default_ppr, raw_styles = parse_styles(styles_xml)
    body = doc_xml.find(f"{W}body")
    if body is None:
        raise ValueError("Invalid DOCX: missing w:body")

    # 1. Page setup checks (for style_12pt)
    if preset == "style_12pt":
        sect_pr = body.find(f"{W}sectPr")
        if sect_pr is not None:
            pg_sz = sect_pr.find(f"{W}pgSz")
            pg_mar = sect_pr.find(f"{W}pgMar")
            if pg_sz is not None:
                w_val = int(w_attr(pg_sz, "w") or "0")
                h_val = int(w_attr(pg_sz, "h") or "0")
                if abs(w_val - 12240) > 100 or abs(h_val - 15840) > 100:
                    findings.append({
                        "severity": "WARN",
                        "rule": "page_size_letter",
                        "location": "sectPr",
                        "detail": f"Page size is {w_val/20:.1f}x{h_val/20:.1f} pt; style_12pt expects Letter (612x792 pt).",
                    })
            if pg_mar is not None:
                top = int(w_attr(pg_mar, "top") or "0") / 20.0
                bottom = int(w_attr(pg_mar, "bottom") or "0") / 20.0
                left = int(w_attr(pg_mar, "left") or "0") / 20.0
                right = int(w_attr(pg_mar, "right") or "0") / 20.0
                if any(abs(a - b) > 3.0 for a, b in [(top, 72), (bottom, 72), (left, 90), (right, 90)]):
                    findings.append({
                        "severity": "WARN",
                        "rule": "page_margins",
                        "location": "sectPr",
                        "detail": f"Margins top/bottom/left/right = {top:.1f}/{bottom:.1f}/{left:.1f}/{right:.1f} pt; expected ~72/72/90/90 pt.",
                    })

    # 2. Revision/comment state for response_letter
    if preset == "response_letter":
        if settings_xml is not None and settings_xml.find(f"{W}trackRevisions") is not None:
            findings.append({
                "severity": "FAIL",
                "rule": "response_tracking_off",
                "location": "word/settings.xml",
                "detail": "Track Changes is ON; final Response to Reviewers must have tracking OFF.",
            })
        ins_cnt = len(list(doc_xml.iter(f"{W}ins")))
        del_cnt = len(list(doc_xml.iter(f"{W}del")))
        if ins_cnt or del_cnt:
            findings.append({
                "severity": "FAIL",
                "rule": "response_zero_revisions",
                "location": "word/document.xml",
                "detail": f"Found {ins_cnt} insertions and {del_cnt} deletions; final Response must have 0 revisions.",
            })
        if comments_xml is not None and len(list(comments_xml.iter(f"{W}comment"))) > 0:
            findings.append({
                "severity": "FAIL",
                "rule": "response_zero_comments",
                "location": "word/comments.xml",
                "detail": "Found residual Word comments; final Response must have 0 comments.",
            })

    # 3. Paragraph-level checks
    paragraphs = body.findall(f"{W}p")
    blank_streak = 0
    non_tnr_fonts: set[str] = set()
    colored_paragraphs: list[int] = []
    body_size_mismatches: list[tuple[int, float]] = []
    body_line_mismatches: list[tuple[int, str]] = []
    heading_issues: list[str] = []
    caption_issues: list[str] = []
    text_defects: list[dict[str, Any]] = []
    structure_items: list[dict[str, Any]] = []

    for p_idx, p in enumerate(paragraphs, 1):
        text = extract_paragraph_text(p)
        stripped = text.strip()

        if not stripped:
            has_obj = any(
                node.tag in (f"{W}drawing", f"{W}br", f"{W}pict")
                for node in p.iter()
            )
            if not has_obj:
                blank_streak += 1
                if blank_streak == 2:
                    findings.append({
                        "severity": "FAIL",
                        "rule": "no_repeated_blank_paragraphs",
                        "location": f"P{p_idx}",
                        "detail": "Repeated blank paragraphs detected (use paragraph spacing or real page breaks instead).",
                    })
            continue
        blank_streak = 0

        ppr_local = parse_ppr(p.find(f"{W}pPr"))
        srpr, sppr, style_name = resolve_style(ppr_local.get("style"), raw_styles, default_rpr, default_ppr)
        eff_ppr = dict(sppr)
        eff_ppr.update(ppr_local)

        if eff_ppr.get("shading"):
            findings.append({
                "severity": "FAIL",
                "rule": "no_paragraph_shading",
                "location": f"P{p_idx}",
                "detail": f"Shaded paragraph detected (fill={eff_ppr['shading']}).",
            })

        h_level = is_heading(style_name, stripped)
        cap_kind = is_caption(style_name, stripped)
        structure_items.append({
            "location": f"P{p_idx}",
            "text": stripped,
            "heading_level": h_level,
            "caption_kind": cap_kind,
        })

        run_sizes: list[float] = []
        run_bolds: list[bool] = []
        for r in p.findall(f"{W}r"):
            rtxt = "".join(t.text or "" for t in r.findall(f"{W}t"))
            if not rtxt.strip():
                continue
            rr = dict(srpr)
            rr.update(parse_rpr(r.find(f"{W}rPr")))
            font = rr.get("font")
            if font and "times new roman" not in font.lower():
                non_tnr_fonts.add(font)
            col = rr.get("color")
            if col and col not in ("AUTO", "000000"):
                if preset != "response_letter":
                    colored_paragraphs.append(p_idx)
            if "size_pt" in rr:
                run_sizes.append(rr["size_pt"])
            if "bold" in rr:
                run_bolds.append(rr["bold"])

        # Heading checks
        if h_level in (1, 2) and preset != "response_letter":
            if eff_ppr.get("ind_firstLine", 0) > 0:
                heading_issues.append(f"P{p_idx} (H{h_level}): has first-line indent ({eff_ppr['ind_firstLine']/20:.1f} pt); headings must be flush left.")
            if eff_ppr.get("jc") in ("center", "right"):
                heading_issues.append(f"P{p_idx} (H{h_level}): alignment is {eff_ppr.get('jc')}; headings must be left-aligned.")
            if preset == "style_12pt":
                exp_before = 240 if h_level == 1 else 120
                exp_after = 120 if h_level == 1 else 60
                if eff_ppr.get("spacing_before", 0) != exp_before or eff_ppr.get("spacing_after", 0) != exp_after:
                    heading_issues.append(
                        f"P{p_idx} (H{h_level}): before/after={eff_ppr.get('spacing_before',0)/20:.1f}/{eff_ppr.get('spacing_after',0)/20:.1f} pt "
                        f"(expected {exp_before/20:.0f}/{exp_after/20:.0f} pt)."
                    )
                if run_sizes and any(abs(s - 12.0) > 0.5 for s in run_sizes):
                    heading_issues.append(f"P{p_idx} (H{h_level}): font size {sorted(set(run_sizes))} pt (expected 12 pt).")
                if not any(run_bolds):
                    heading_issues.append(f"P{p_idx} (H{h_level}): heading is not bold.")

        # Caption checks
        elif cap_kind and preset != "response_letter":
            if eff_ppr.get("ind_firstLine", 0) > 0:
                caption_issues.append(f"P{p_idx} ({cap_kind}): has first-line indent; captions must have 0 pt indent.")
            if eff_ppr.get("jc") == "center" and len(stripped) > 60:
                caption_issues.append(f"P{p_idx} ({cap_kind}): long caption is centered; should be left-aligned.")
            if run_sizes and any(abs(s - 10.5) > 0.5 for s in run_sizes):
                caption_issues.append(f"P{p_idx} ({cap_kind}): font size {sorted(set(run_sizes))} pt (expected 10.5 pt).")

        # Body paragraph checks (skip very short labels)
        elif len(stripped) >= 40 and preset in ("style_12pt", "apa7_10_5pt"):
            exp_sz = 12.0 if preset == "style_12pt" else 10.5
            if run_sizes:
                dom_sz = max(set(run_sizes), key=run_sizes.count)
                if abs(dom_sz - exp_sz) > 0.5:
                    body_size_mismatches.append((p_idx, dom_sz))
            line = eff_ppr.get("spacing_line")
            rule = eff_ppr.get("line_rule", "auto")
            if preset == "style_12pt":
                if line is not None and not (rule == "exact" and abs(line - 360) <= 10):
                    body_line_mismatches.append((p_idx, f"{line} ({rule})"))
            elif preset == "apa7_10_5pt":
                if line is not None and not (rule == "auto" and abs(line - 360) <= 15):
                    body_line_mismatches.append((p_idx, f"{line} ({rule})"))

        # Text-level hard checks
        for pat, rule_id, msg in [
            (BROKEN_UNIT_RE, "broken_unit_exponent", "Broken unit exponent (use true superscript or Unicode e.g. m⁻², kg⁻¹)"),
            (COLLAPSED_EQ_RE, "collapsed_equation_where_text", "Collapsed equation explanation text"),
            (PLACEHOLDER_RE, "unresolved_placeholder", "Unresolved placeholder"),
            (HYPHEN_RANGE_RE, "hyphen_used_for_numeric_range", "Hyphen used in numeric/year range (use en dash –)"),
        ]:
            m = pat.search(stripped)
            if m:
                text_defects.append({
                    "severity": "FAIL",
                    "rule": rule_id,
                    "location": f"P{p_idx}",
                    "detail": f"{msg}: '{m.group(0)}'",
                })

    if non_tnr_fonts:
        findings.append({
            "severity": "FAIL",
            "rule": "font_times_new_roman_only",
            "location": "document",
            "detail": f"Non-Times New Roman fonts detected: {sorted(non_tnr_fonts)}",
        })
    if colored_paragraphs:
        uniq = sorted(set(colored_paragraphs))
        findings.append({
            "severity": "FAIL",
            "rule": "black_text_only",
            "location": f"P{uniq[0]}.. ({len(uniq)} paragraphs)",
            "detail": f"Non-black text found in paragraphs: {uniq[:15]}",
        })
    if body_size_mismatches:
        exp_sz = 12.0 if preset == "style_12pt" else 10.5
        findings.append({
            "severity": "FAIL",
            "rule": "body_font_size",
            "location": f"{len(body_size_mismatches)} body paragraphs",
            "detail": f"Expected {exp_sz} pt; mismatches (first 10): {body_size_mismatches[:10]}",
        })
    if body_line_mismatches:
        exp_line = "fixed 18 pt (360 exact)" if preset == "style_12pt" else "1.5 lines (360 auto)"
        findings.append({
            "severity": "WARN",
            "rule": "body_line_spacing",
            "location": f"{len(body_line_mismatches)} body paragraphs",
            "detail": f"Expected {exp_line}; mismatches (first 10): {body_line_mismatches[:10]}",
        })
    for msg in heading_issues[:20]:
        findings.append({"severity": "FAIL", "rule": "heading_hard_format", "location": msg.split(":")[0], "detail": msg})
    for msg in caption_issues[:20]:
        findings.append({"severity": "FAIL", "rule": "caption_hard_format", "location": msg.split(":")[0], "detail": msg})

    findings.extend(text_defects[:30])
    findings.extend(audit_tables(body, preset, default_rpr, raw_styles))

    structure_report: dict[str, Any] | None = None
    if check_structure and preset != "response_letter":
        struct_findings, structure_report = audit_structure_and_language(
            structure_items, mode=mode, lang_opt=lang_opt
        )
        findings.extend(struct_findings)

    fails = sum(1 for f in findings if f["severity"] == "FAIL")
    warns = sum(1 for f in findings if f["severity"] == "WARN")
    status = "NOT READY" if fails > 0 else ("MINOR FIX" if warns > 0 else "READY")

    report: dict[str, Any] = {
        "file": str(docx_path),
        "preset": preset,
        "status": status,
        "fail_count": fails,
        "warn_count": warns,
        "findings": findings,
    }
    if structure_report is not None:
        report["structure"] = structure_report
    return report


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Audit DOCX (or Markdown/text draft) against hard formatting & structure rules."
    )
    parser.add_argument("target", type=Path, help="Path to target .docx, .md, or .txt file")
    parser.add_argument(
        "--preset",
        choices=["style_12pt", "apa7_10_5pt", "response_letter"],
        default="style_12pt",
        help="Formatting preset (default: style_12pt)",
    )
    parser.add_argument(
        "--mode",
        choices=["imrad", "nature"],
        default="imrad",
        help="Manuscript structure mode (default: imrad)",
    )
    parser.add_argument(
        "--lang",
        choices=["auto", "en", "zh"],
        default="auto",
        help="Manuscript language for word/fragment checks (default: auto)",
    )
    parser.add_argument(
        "--no-structure",
        action="store_true",
        help="Skip section word-count, paragraph rhythm, contraction, and Chinese spacing checks",
    )
    parser.add_argument("--json-out", type=Path, default=None, help="Optional path to save JSON report")
    args = parser.parse_args()

    if not args.target.exists():
        print(f"ERROR: File not found: {args.target}", file=sys.stderr)
        return 2

    if args.target.suffix.lower() == ".docx":
        report = audit_docx(
            args.target,
            args.preset,
            check_structure=not args.no_structure,
            mode=args.mode,
            lang_opt=args.lang,
        )
    else:
        report = audit_plain_text(args.target, mode=args.mode, lang_opt=args.lang)

    if args.json_out:
        args.json_out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(f"File:   {report['file']}")
    print(f"Preset: {report['preset']}")
    print(f"Status: {report['status']} (FAIL={report['fail_count']}, WARN={report['warn_count']})")

    if "structure" in report and report["structure"]["sections"]:
        st = report["structure"]
        print(
            f"Structure ({st['mode']}, lang={st['language']}, full={st['is_full_manuscript']}): "
            f"net_body_words={st['total_net_body_words']}"
        )
        for sec_name, info in st["sections"].items():
            sub_note = f", subs={info['subsection_count']}" if info["subsection_count"] else ""
            print(f"  - {sec_name}: {info['words']} words ({info['paragraphs']} paras{sub_note})")
            for sub_title, sub_info in info["subsections"].items():
                print(f"      * {sub_title}: {sub_info['words']} words {sub_info['paragraph_words']}")

    for f in report["findings"]:
        print(f"  [{f['severity']}] {f['rule']} @ {f['location']}: {f['detail']}")

    return 0 if report["fail_count"] == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
