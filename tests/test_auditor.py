"""Zero-dependency self-test suite for scripts/audit_docx_hard_format.py."""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "audit_docx_hard_format.py"

CONTENT_TYPES = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="xml" ContentType="application/xml"/>
  <Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>
  <Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>
</Types>"""

RELS = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>
</Relationships>"""

STYLES = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:styles xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:docDefaults>
    <w:rPrDefault><w:rPr>
      <w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/>
      <w:color w:val="000000"/>
      <w:sz w:val="24"/>
    </w:rPr></w:rPrDefault>
    <w:pPrDefault><w:pPr>
      <w:spacing w:before="0" w:after="0" w:line="360" w:lineRule="exact"/>
    </w:pPr></w:pPrDefault>
  </w:docDefaults>
  <w:style w:type="paragraph" w:styleId="Heading1"><w:name w:val="Heading 1"/></w:style>
  <w:style w:type="paragraph" w:styleId="Heading2"><w:name w:val="Heading 2"/></w:style>
</w:styles>"""


def words(n: int, seed: str = "soil") -> str:
    vocab = [seed, "carbon", "storage", "increased", "across", "temperate", "catchment", "profiles", "under", "warming"]
    return " ".join(vocab[i % len(vocab)] for i in range(n)) + "."


def make_p(text: str, heading: int = 0) -> str:
    if heading == 1:
        ppr = '<w:pPr><w:pStyle w:val="Heading1"/><w:spacing w:before="240" w:after="120" w:line="360" w:lineRule="exact"/></w:pPr>'
        rpr = '<w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman"/><w:b/><w:color w:val="000000"/><w:sz w:val="24"/></w:rPr>'
    elif heading == 2:
        ppr = '<w:pPr><w:pStyle w:val="Heading2"/><w:spacing w:before="120" w:after="60" w:line="360" w:lineRule="exact"/></w:pPr>'
        rpr = '<w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman"/><w:b/><w:color w:val="000000"/><w:sz w:val="24"/></w:rPr>'
    else:
        ppr = '<w:pPr><w:spacing w:before="0" w:after="0" w:line="360" w:lineRule="exact"/><w:ind w:firstLine="360"/></w:pPr>'
        rpr = '<w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman"/><w:color w:val="000000"/><w:sz w:val="24"/></w:rPr>'
    return f"<w:p>{ppr}<w:r>{rpr}<w:t>{escape(text)}</w:t></w:r></w:p>"


def make_three_line_table() -> str:
    def cell(txt: str, hdr: bool = False) -> str:
        borders = '<w:tcBorders><w:bottom w:val="single" w:sz="6" w:color="000000"/></w:tcBorders>' if hdr else ""
        return (
            f"<w:tc><w:tcPr>{borders}</w:tcPr>"
            f'<w:p><w:r><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman"/>'
            f'<w:color w:val="000000"/><w:sz w:val="18"/></w:rPr><w:t>{escape(txt)}</w:t></w:r></w:p></w:tc>'
        )
    return (
        '<w:tbl><w:tblPr><w:tblBorders>'
        '<w:top w:val="single" w:sz="8" w:color="000000"/>'
        '<w:bottom w:val="single" w:sz="8" w:color="000000"/>'
        '<w:left w:val="none"/><w:right w:val="none"/><w:insideH w:val="none"/><w:insideV w:val="none"/>'
        "</w:tblBorders></w:tblPr>"
        f"<w:tr>{cell('Site', True)}{cell('Stock', True)}</w:tr>"
        f"<w:tr>{cell('Basin A')}{cell('12.4')}</w:tr></w:tbl>"
    )


def write_docx(path: Path, body_xml: str) -> None:
    sect = '<w:sectPr><w:pgSz w:w="12240" w:h="15840"/><w:pgMar w:top="1440" w:bottom="1440" w:left="1800" w:right="1800"/></w:sectPr>'
    doc = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
        f"<w:body>{body_xml}{sect}</w:body></w:document>"
    )
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("[Content_Types].xml", CONTENT_TYPES)
        zf.writestr("_rels/.rels", RELS)
        zf.writestr("word/styles.xml", STYLES)
        zf.writestr("word/document.xml", doc)


def run_audit(target: Path, *extra: str) -> tuple[int, dict]:
    out_json = target.with_suffix(".report.json")
    cmd = [sys.executable, str(SCRIPT), str(target), "--json-out", str(out_json), *extra]
    res = subprocess.run(cmd, capture_output=True, text=True)
    return res.returncode, json.loads(out_json.read_text(encoding="utf-8"))


def main() -> int:
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)

        # 1. Compliant 6,573-word IMRaD + Conclusions manuscript
        good_parts = [
            make_p("Abstract", 1),
            make_p(words(220)),
            make_p("1. Introduction", 1),
            *[make_p(words(190)) for _ in range(5)],
            make_p("2. Materials and methods", 1),
            make_p("2.1 Study area and data compilation", 2),
            *[make_p(words(225)) for _ in range(4)],
            make_p("2.2 Statistical modeling and validation", 2),
            *[make_p(words(225)) for _ in range(4)],
            make_p("3. Results", 1),
            make_p("3.1 Spatial patterns of carbon stocks", 2),
            make_p("Topsoil carbon storage increased by 18% from north to south across the basin (Fig. 1). " + words(260)),
            make_p("3.2 Environmental controls on carbon storage", 2),
            make_p("Mean annual temperature showed a strong negative relationship with surface stocks (Fig. 2). " + words(270)),
            make_p("3.3 Regional projections under warming", 2),
            make_p("Projected stocks declined modestly across upland zones while remaining stable near valleys (Fig. 3). " + words(250)),
            make_three_line_table(),
            make_p("4. Discussion", 1),
            make_p("4.1 Moisture governs topsoil carbon retention", 2),
            make_p(words(380)), make_p(words(145)), make_p(words(245)),
            make_p("4.2 Soil texture moderates warming responses", 2),
            make_p(words(360)), make_p(words(155)), make_p(words(235)),
            make_p("4.3 Comparisons with previous syntheses", 2),
            make_p(words(350)), make_p(words(210)),
            make_p("4.4 Uncertainties and management implications", 2),
            make_p(words(330)), make_p(words(170)),
            make_p("5. Conclusions", 1),
            make_p(words(200)),
            make_p("References", 1),
            make_p("Smith, A. (2020). This don't and soc_g_kg stay ignored inside References."),
        ]
        good_docx = tmp / "good.docx"
        write_docx(good_docx, "".join(good_parts))
        rc_good, rep_good = run_audit(good_docx, "--preset", "style_12pt")
        assert rc_good == 0, f"Expected good docx exit 0, got {rc_good}: {rep_good['findings']}"
        assert rep_good["status"] == "READY", f"Expected READY, got {rep_good}"
        assert 6500 <= rep_good["structure"]["total_net_body_words"] <= 7500

        # 2. Defective manuscript verifying all 11 rule classes
        bad_parts = [
            make_p("Abstract", 1),
            make_p(words(200)),
            make_p("1. Introduction", 1),
            make_p(words(45)),
            make_p("We don't think this contraction belongs here " + words(120)),
            make_p("2. Materials and methods", 1),
            make_p("2.1 Methods overview", 2),
            make_p(words(400)),
            make_p("3. Results", 1),
            make_p("3.1 Overlong and code-polluted results", 2),
            make_p(
                "In OptionB under soc_g_kg, mean stocks were 12.1, 14.3, 16.5, 18.2, and 21.4 g per kg across five sites. "
                "Meanwhile SOC, ROC, TN, BD, RMSE, and MAE changed simultaneously across all plots. "
                + words(130)
            ),
            make_p(words(160)),
            make_p(words(160)),
            make_p("4. Discussion", 1),
            make_p("4.1 Mechanically equal AI paragraphs", 2),
            make_p(words(160)), make_p(words(162)), make_p(words(158)),
        ]
        bad_docx = tmp / "bad.docx"
        write_docx(bad_docx, "".join(bad_parts))
        _, rep_bad = run_audit(bad_docx, "--preset", "style_12pt")
        rules_hit = {f["rule"] for f in rep_bad["findings"]}
        expected_rules = {
            "missing_conclusions_section",
            "net_body_word_count_budget",
            "results_subsection_over_cap",
            "results_subsection_too_many_paragraphs",
            "results_sentence_number_overload",
            "results_acronym_overload",
            "no_internal_code_underscores",
            "no_internal_model_codes",
            "discussion_uniform_paragraph_lengths",
            "short_fragment_paragraph",
            "no_english_contractions",
        }
        missing = expected_rules - rules_hit
        assert not missing, f"Missed rules: {missing}"

        # 3. Chinese spacing rules
        zh_bad = tmp / "zh_bad.md"
        zh_bad.write_text(
            "# 3. 结果\n\n## 3.1 碳储量变化\n\n表层土壤有机碳增加了 23kg，且在0–20cm深度范围显著提高，其余观测结果保持稳定趋势以便满足基础段落字数测试需要并验证中文数字前空格与数字单位间空格检查规则是否生效，进一步补充常规文字确保不触发碎段。\n",
            encoding="utf-8",
        )
        _, rep_zh_bad = run_audit(zh_bad)
        zh_rules = {f["rule"] for f in rep_zh_bad["findings"]}
        assert "zh_no_space_before_number" in zh_rules
        assert "zh_space_between_number_and_unit" in zh_rules

        zh_good = tmp / "zh_good.md"
        zh_good.write_text(
            "# 3. 结果\n\n## 3.1 碳储量变化\n\n表层土壤有机碳增加了23 kg，且在0–20 cm深度范围显著提高15.4 %，其余观测结果保持稳定趋势以便满足基础段落字数测试需要并验证中文数字前不空格而数字与单位间保留一个半角空格时完全通过检查且无任何误报警告，同时在深层剖面中继续呈现平缓下降的变化特征。\n",
            encoding="utf-8",
        )
        _, rep_zh_good = run_audit(zh_good)
        assert rep_zh_good["fail_count"] == 0 and rep_zh_good["warn_count"] == 0, rep_zh_good["findings"]

    print("ALL AUDITOR SELF-TESTS PASSED (3/3 suites)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
