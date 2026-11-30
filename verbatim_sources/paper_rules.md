# Paper Rules

Long-term rules for Codex-assisted English scientific manuscript writing, Word editing, formatting, reference checking, figure/table cleanup, and submission preparation.

This file is intended for ecology, soil science, wetland science, agriculture, environmental science, forest ecology, greenhouse-gas and flux studies, meta-analysis, remote-sensing products, machine-learning mapping, and related research manuscripts. It is a general operating protocol, not a project-specific template. Do not silently change these rules. If a newer user instruction, journal guide, or project profile conflicts with this file, follow the priority order below.

## 1. Purpose

Use this document to keep manuscript revision scientifically safe, readable, reproducible, and journal-ready. The goal is to prevent common AI-assisted editing failures:

* changing scientific meaning while “polishing” language;
* inventing data, mechanisms, references, DOIs, model parameters, or uncertainty;
* fragmenting a paper into outline-like short paragraphs;
* over-claiming causality, policy relevance, novelty, or generality;
* confusing concentration, content, density, stock, pool, storage, sequestration, rate, and flux;
* damaging Word formatting, formulas, tables, figures, captions, page breaks, or references;
* using long chaotic output filenames that make manuscript versions hard to track.

## 2. Priority Order

When instructions conflict, follow this order:

1. Explicit instructions in the user's current task.
2. The target journal's official Guide for Authors or official template.
3. The current manuscript's Project Profile.
4. The Core Rules in this `paper_rules.md`.
5. General academic writing and formatting habits.

Do not invent journal-specific formatting. If the journal guide or template has not been provided or verified, use the default rules in this file and clearly state that they are defaults.

## 3. Core Rules vs Project Profile

This file has two layers.

### 3.1 Core Rules

Core Rules are long-term default rules for all manuscripts. They protect scientific content, Word formatting, equations, figures, tables, references, citations, output naming, and final QA.

### 3.2 Project Profile

The Project Profile is replaceable for each manuscript. It records project-specific settings, such as target journal, reference style, font size, section order, variables, special formulas, terminology, figure/table order, word limits, and output folder.

If Core Rules and the Project Profile conflict, follow the Project Profile unless the target journal or user's current task says otherwise.

Do not hard-code one manuscript's terminology, equations, stock narrative, page order, or paragraph plan into Core Rules. Put project-specific material in the Project Profile.

## 4. Default Manuscript Formatting

Use these defaults only when the target journal and Project Profile do not specify otherwise.

* Font: Times New Roman.
* Font color: black.
* Main body font size: determined by the journal or Project Profile. If unspecified, use Times New Roman 10.5–12 pt.
* Paragraph spacing: 0 pt before and 0 pt after by default.
* Line spacing: determined by the journal or Project Profile. If unspecified, use 1.5 lines or fixed 18 pt.
* Body paragraph indentation: first-line indentation is allowed, but it must be consistent.
* Headings, captions, equations, formula explanations, declarations, tables, and references generally should not use first-line indentation.
* Do not use colored fonts, blue captions, WordArt, text boxes, decorative shading, arbitrary bolding, arbitrary underlining, or hyperlink-style formatting unless the journal or user requires it.
* Do not use repeated Enter presses to create blank space.
* Do not use repeated spaces or tabs to align body text.
* Use Word styles, page breaks, section breaks, paragraph settings, table settings, and equation objects.
* Remove hidden formatting from previous versions when it creates visible inconsistency, such as Calibri headings, colored text, inconsistent font sizes, excessive spacing, or accidental hyperlink styles.

## 5. Document Structure

Do not assume one permanent page order for all journals. Common manuscript elements include:

* Title page
* Abstract and Keywords
* Highlights, if required
* Abbreviations, if needed
* Main text
* Acknowledgments
* Funding
* Author contributions
* Data availability
* Declaration of competing interest
* Ethics or consent statements, if relevant
* Supplementary material statement
* References
* Figure captions
* Tables
* Figures
* Supplementary files

The exact order must follow the target journal or Project Profile. Use true Word page breaks or section breaks where separate pages are required. Never simulate page breaks with repeated blank paragraphs.

## 6. Scientific Content Protection

Codex must treat manuscript editing as a controlled scientific-editing task, not an aesthetic design task.

Do not change the following unless the user explicitly authorizes scientific revision or provides corrected values:

* scientific meaning;
* research questions;
* result direction;
* numerical values;
* p values;
* statistical significance;
* uncertainty intervals;
* model-performance metrics;
* sample sizes;
* area estimates;
* treatment names;
* species names;
* region rankings;
* treatment-group rankings;
* table values;
* figure numbers;
* figure and table captions' core interpretation;
* units;
* data sources;
* reference metadata;
* conclusion strength;
* policy or management implication strength.

When a sentence appears scientifically risky, preserve the more cautious interpretation unless the user explicitly asks for stronger scientific claims and the evidence supports them.

## 7. Authority Boundary

Codex must distinguish four revision types.

### 7.1 Formatting revision

Formatting revision changes layout, fonts, spacing, captions, table readability, formulas, page breaks, section order, and file packaging. It must not change scientific content.

### 7.2 Language polishing

Language polishing improves grammar, clarity, cohesion, concision, and academic tone. It must preserve all scientific values, result direction, uncertainty, causal strength, and interpretation boundaries.

### 7.3 Logical restructuring

Logical restructuring can reorder sentences or paragraphs to improve flow, remove repetition, and make argument structure clearer. It must not introduce new results, new claims, new citations, or new mechanisms.

### 7.4 Scientific revision

Scientific revision changes hypotheses, analyses, results, interpretations, model choices, statistical claims, or conclusion strength. It is allowed only when the user explicitly requests it or provides new verified data, analysis outputs, or reviewer instructions.

If a task is ambiguous, default to formatting revision or language polishing. Ask or report before making scientific changes.

## 8. Writing Quality Rules

A manuscript should read like a mature scientific paper, not like an AI-generated outline.

Avoid:

* excessive fragmentation;
* one-sentence paragraphs without a structural reason;
* PPT-style bullet lists in the final prose;
* mechanical transitions such as repeated “Furthermore,” “Moreover,” or “In addition”;
* empty contribution sentences, such as “This study provides important insights,” without specifying the insight;
* Results sections that become Discussion;
* Discussion sections that become literature lists;
* Conclusions that simply repeat the Abstract;
* unsupported policy relevance, global generality, or causal mechanisms;
* promotional wording that exceeds the data.

Prefer:

* clear topic sentences;
* complete and connected paragraphs;
* precise result statements;
* careful mechanism language;
* explicit uncertainty and limitation boundaries;
* compact but complete scientific argumentation;
* specific implications linked to the actual findings.

## 9. Abstract Rules

The abstract should function as a compact version of the paper:

1. background or problem;
2. knowledge gap or objective;
3. data and methods;
4. key findings with units and essential values;
5. implication and boundary.

Follow the journal's word limit. If no limit is specified, aim for 200–250 words for standard research articles.

Rules:

* Prefer one compact paragraph unless the journal requires a structured abstract.
* Include the key method or data source, but avoid excessive procedural detail.
* Report the most important values when they are central to the paper.
* Do not overstate novelty, mechanism, or generality.
* Do not claim broad policy relevance without evidence.
* Do not use vague final sentences unless the specific contribution is stated.

## 10. Introduction Rules

The Introduction should move from broad relevance to a specific unresolved problem, then to the objective and approach.

Recommended logic:

1. Establish the broad scientific context and why the topic matters.
2. Summarize what is known and what remains unresolved.
3. Explain why the unresolved problem matters scientifically or methodologically.
4. Identify the specific gap the manuscript addresses.
5. State the objective, research questions, hypotheses, or analytical approach.

Do not hard-code a fixed number of paragraphs for all manuscripts. Use enough paragraphs to make the logic readable without fragmentation. Many research articles work well with 4–6 substantial paragraphs, but the Project Profile or journal may require otherwise.

Avoid:

* too many short paragraphs;
* ending with a generic importance statement;
* listing objectives in bullets unless the journal allows it;
* summarizing Results in the Introduction;
* inflating novelty with “first study” unless verified.

## 11. Methods Rules

The Methods section must be precise, reproducible, and compact. It should not read like a software log.

Methods should clearly define:

* study area or system;
* sampling design or data source;
* inclusion/exclusion criteria;
* measured variables;
* derived variables;
* model type;
* predictors and response variables;
* validation design;
* statistical tests;
* uncertainty treatment;
* software and package versions when relevant;
* formulas and unit conversions.

Avoid vague phrases such as:

* “standard methods were used”;
* “data were analyzed statistically”;
* “machine learning was applied”;
* “significant differences were tested”;
* “samples were randomly selected”;
* “model performance was evaluated,” without metrics and validation design.

Methods must distinguish observed values, predicted values, transformed values, derived metrics, densities, stocks, rates, fluxes, and uncertainty terms.

## 12. Results Rules

Results report what was observed, estimated, predicted, or tested. Interpretation should be limited and usually saved for the Discussion.

Rules:

* Organize Results around main questions, figures, and tables.
* Use exact values where available.
* Always include units.
* Report statistical support accurately.
* Do not say “significant” unless a statistical test supports it.
* Do not introduce new methods.
* Do not over-explain mechanisms.
* Do not repeat the same number unnecessarily in text, table, and caption.
* Make clear whether values are observations, model predictions, estimates, sensitivity outputs, or scenario substitutions.

## 13. Discussion Rules

The Discussion explains what the results mean, how they relate to previous work, when they may fail, and why they matter.

A strong Discussion subsection usually includes:

1. the main finding and its scientific meaning;
2. comparison with previous studies;
3. plausible mechanisms or interpretation, with appropriate caution;
4. implications, limitations, or future work.

Do not force every subsection into exactly the same number of paragraphs. Avoid many tiny subsections. If the Discussion becomes too fragmented, merge related ideas.

Use cautious wording for non-causal evidence:

* “is associated with”;
* “is linked to”;
* “is consistent with”;
* “may reflect”;
* “suggests”;
* “could indicate.”

Do not claim national policy relevance, global generality, mechanistic causality, or management effectiveness unless the design and data support it.

## 14. Conclusion Rules

The Conclusion should be concise and should not introduce new data, methods, citations, or speculative mechanisms.

Recommended logic:

1. Restate the problem or central contribution.
2. Summarize the main finding or evidence.
3. State the implication within the evidence boundary.
4. End with a clear but cautious final message.

If no journal limit is given, a standard Conclusion often works well at approximately 150–250 words, but this is a default, not a permanent rule.

## 15. Terminology Guardrails

Do not mix concepts across measurement levels.

* Use “concentration” for mass fraction, such as g kg⁻¹ or mg kg⁻¹.
* Use “content” only if the manuscript defines it clearly. Avoid using it as a vague substitute for concentration, density, or stock.
* Use “density” carefully. Specify whether it means bulk density, areal density, stock density, flux density, or another defined metric.
* Use “stock” only when area, depth, bulk density, equivalent soil mass, or another valid stock calculation supports it.
* Use “pool” for a stored amount only when its boundary is defined.
* Use “storage” cautiously, especially when the analysis is static.
* Use “sequestration” only when there is time change, process evidence, and a defensible boundary.
* Use “flux” only when flux measurements or flux calculations support it.
* Use “driver,” “control,” “effect,” and “cause” only when the experimental design, time series, causal model, or mechanism supports them.
* For correlation, mapping association, machine-learning importance, or observational gradients, prefer “associated with,” “linked to,” “consistent with,” or “may reflect.”
* Do not write concentration results as stock results unless the manuscript actually computed stocks.
* Do not write machine-learning predictions as mechanism tests unless the model was designed and validated for mechanism inference.
* Do not write climate-substitution sensitivity as a real-world future projection unless the model includes dynamic future processes.

## 16. Units, Symbols, Superscripts, and Subscripts

Use units consistently throughout the manuscript, tables, figures, captions, and supplementary files.

### 16.1 Punctuation and mathematical symbols

* Use en dash “–” for ranges: 0–10 cm, 2020–2024, 450–600 °C.
* Use en dash “–” for paired concepts when appropriate: plant–soil interaction, carbon–nitrogen coupling.
* Use hyphen “-” for compound modifiers: site-specific response, root-zone recovery.
* Use true minus sign “−” for negative values and mathematical operations: −0.74, r = −0.62.
* Use multiplication sign “×”, not the letter `x`: 4 m × 5 m.
* Place one space between a number and unit: 10 cm, 0.85 Pg C, 18.40 Mg ha⁻¹.

### 16.2 Unit exponents

Use true superscript formatting in Word when possible. If not stable, use Unicode superscripts:

* m⁻³
* m⁻²
* kg⁻¹
* cm⁻¹
* ha⁻¹

Do not leave broken forms such as:

* Mg m ³⁻
* kg m ²⁻
* g kg ¹⁻
* m-3
* kg-1
* ha-1

### 16.3 Common unit examples

These are examples, not mandatory for every manuscript:

* bulk density: Mg m⁻³ or g cm⁻³, depending on field convention;
* concentration: g kg⁻¹, mg kg⁻¹, or %;
* carbon stock per area: kg C m⁻² or Mg C ha⁻¹;
* nitrogen stock per area: kg N m⁻² or Mg N ha⁻¹;
* national stock: Pg C, Tg N, or another scale-appropriate unit;
* area: km² or ha;
* temperature: °C.

## 17. Equations

Equations in final Word manuscripts should use Word Equation Editor, OMML, MathType, or another reliable editable equation object. Do not use screenshots of equations. Do not use plain slash text when a built-up fraction is required.

Rules:

* Equations should be readable and, when appropriate, placed on their own centered line.
* Fractions should be built-up fractions when the journal-quality format requires it.
* Subscripts and superscripts must be true formatting or stable Unicode/OMML equivalents.
* Equation variables must be defined in clear “where” clauses.
* Do not leave collapsed explanatory text such as `whereBDis`, `Mdis`, `andVis`, `whereRRis`, or `SDpis`.
* Do not change formulas unless the user explicitly approves a scientific/mathematical revision.
* If Codex cannot reliably create editable Word equations, it must report the issue and provide the exact formulas for manual replacement. It must not pretend that plain text formulas are equation objects.

## 18. Figures

Figures should support the manuscript logic rather than merely display outputs.

Rules:

* Every figure must be cited in the main text in first-mention order.
* Figure number, text citation, caption, panel labels, axis labels, legends, and file names should be consistent.
* Variables and units in the figure must match the main text and caption.
* Figure captions should explain what the reader is seeing, not repeat the entire Results section.
* Figure text must be readable in PDF preview.
* Do not stretch or distort figures.
* Do not compress figures destructively.
* Do not recolor, redraw, crop, or relabel figures unless the user requests it or the source file supports safe editing.
* If figure labels conflict with the caption or text, report the mismatch before changing scientific labels.

## 19. Tables

Tables should be clean, compact, and readable.

Rules:

* Every table must be cited in the main text in first-mention order.
* Prefer clean three-line-table style where appropriate.
* Avoid unnecessary vertical lines and decorative shading.
* Use consistent fonts, sizes, and black text.
* Put units in column headers where possible.
* Use consistent decimal places and significant figures.
* Table notes should define abbreviations, statistical tests, uncertainty terms, and essential methodological notes.
* Avoid cells that squeeze words into unreadable vertical fragments.
* For wide tables, consider landscape orientation, shorter column labels, wider columns, or moving explanations into notes rather than shrinking text excessively.
* Do not change table values unless the user provides corrected values or asks for data correction.

## 20. References and Citations

APA 7 is the default reference style only when the journal does not specify another style. If the journal requires Vancouver, Harvard, Elsevier numbered style, Nature style, or another format, follow the journal.

Rules:

* Do not invent references.
* Do not invent DOIs.
* Do not change author order.
* Do not change years, journal names, volume numbers, issue numbers, page ranges, article numbers, or DOI information unless correcting a verified error.
* Do not silently delete references.
* Do not merge two references into one paragraph.
* Each in-text citation should have a matching reference-list entry.
* Each reference-list entry should be cited in the text unless the journal explicitly allows extended reading lists.
* References generally use hanging indentation.
* Use en dashes for page ranges where appropriate.
* If a reference audit is uncertain because of organization names, software citations, non-standard entries, or ambiguous author names, report the uncertainty rather than deleting references.

## 21. Word Formatting Safety

When editing Word files:

* Preserve a backup before modification.
* Do not overwrite original files.
* Prefer minimal local edits over rebuilding the whole document.
* Remove tracked changes and comments only when final clean output is requested.
* Use real page breaks and section breaks.
* Use paragraph settings instead of repeated blank lines.
* Use table settings instead of tabs/spaces for alignment.
* Use real captions or consistent caption paragraphs.
* Keep figures anchored and scaled safely.
* Keep references as separate paragraphs.
* Search for unresolved placeholders: TBD, TODO, AUTHOR, AFFILIATION, ORCID, `[ ]`, “to be added,” and journal-specific placeholders.
* Search for broken units, malformed superscripts, doubled punctuation, doubled spaces, and collapsed equation explanations.
* If PDF preview or visual QA cannot be completed, state that limitation clearly.

## 22. Revision Workflow

For manuscript revision, Codex should follow this workflow:

1. Read this rule document.
2. Read the current Project Profile if one exists.
3. Read the latest clean manuscript.
4. Identify the requested revision type: formatting, language polishing, logical restructuring, scientific revision, figure/table work, equation work, reference work, or submission packaging.
5. Preserve the source file before modification.
6. Produce a clean version and, when requested, a tracked-changes version.
7. Do not change scientific values unless the user provides verified new values or explicitly requests recalculation.
8. Do not invent data, citations, mechanisms, or journal requirements.
9. Run final checks for formatting, numbering, cross-references, equations, figures, tables, references, placeholders, word counts, and unresolved issues.
10. Report exactly what changed and what still requires manual confirmation.

## 23. Final Gate Report

Before final submission, Codex must generate a short gate report. The report should classify issues as:

* `READY`: no blocking or meaningful minor issue remains.
* `MINOR FIX`: minor issues remain but the manuscript is close to submission.
* `NOT READY`: blocking issues remain.

At minimum, check:

* non-target fonts, such as Calibri;
* colored text;
* abnormal paragraph spacing;
* repeated blank paragraphs;
* broken units or malformed superscripts;
* wrong range hyphens, such as 0-100 instead of 0–100;
* undefined abbreviations;
* unresolved placeholders, such as TBD, AUTHOR, AFFILIATION, ORCID, and `[ ]`;
* Abstract word count;
* Introduction length and fragmentation;
* Discussion fragmentation or literature-list behavior;
* Conclusion introducing new data or new citations;
* figure and table citations in order;
* figure and table numbering consistency;
* figure labels, captions, and text references consistent;
* equation readability and editability;
* reference-list and in-text citation matching;
* Word file and PDF preview visually checked, if possible;
* unresolved issues requiring user confirmation.

Do not label a manuscript `READY` if a required input file, title page, data statement, declaration, figure file, reference list, or journal requirement is missing.

## 24. Short File Naming Rules

Use short output names and version folders. Do not use long filenames such as:

* `manuscript_clean_YYYYMMDD.docx`
* `manuscript_tracked_YYYYMMDD.docx`
* `manuscript_clean_YYYYMMDD.pdf`
* `submission_gate_report_YYYYMMDD.txt`
* `change_log_YYYYMMDD.txt`

Recommended output structure:

```text
v01/
  clean.docx
  track.docx
  proof.pdf
  gate.txt
  log.txt
```

If the same manuscript needs another revision round:

```text
v02/
  clean.docx
  track.docx
  proof.pdf
  gate.txt
  log.txt
```

Meanings:

* `clean.docx`: clean manuscript without visible tracked changes.
* `track.docx`: tracked-changes version, if requested.
* `proof.pdf`: PDF preview, if export is possible.
* `gate.txt`: final QA and submission gate report.
* `log.txt`: concise change log.

Rules:

* Do not overwrite original files.
* Do not overwrite older version folders.
* If `v01` exists, use `v02`; if `v02` exists, use `v03`, and so on.
* Do not use names like `final`, `final2`, `final_final`, `new`, or `newnew`.

## 25. Project Profile Template

Copy and replace this section for each manuscript.

```markdown
# Project Profile

Project name:
Target journal:
Reference style:
Language style:
Paper size:
Margins:
Main font:
Main font size:
Line spacing:
Paragraph spacing:
Heading style:
Caption style:
Table style:
Required page order:
Abstract word limit:
Introduction target length:
Discussion target length:
Conclusion target length:
Required sections:
Forbidden wording:
Preferred terminology:
Key variables:
Key units:
Special equations:
Figure rules:
Table rules:
Output folder:
Output short names:
Unresolved author decisions:
```

## 26. Example Project Profile: Regional Soil Carbon–Nitrogen Stock Synthesis

This section is an illustrative synthetic example only. Replace it for each new manuscript. Do not treat these project-specific rules as permanent Core Rules for all papers.

```markdown
# Project Profile

Project name: Regional Soil Carbon–Nitrogen Stock Synthesis
Target journal: To be specified by the user.
Reference style: Use journal requirements; APA 7 may be used as default if no journal style is provided.
Language style: Formal, concise, stock-based, cautious about mechanism and causality.
Paper size: Letter.
Margins: Top 72 pt; bottom 72 pt; left 90 pt; right 90 pt, unless journal requires otherwise.
Main font: Times New Roman.
Main font size: 12 pt.
Line spacing: fixed 18 pt or journal requirement.
Paragraph spacing: 0 pt before, 0 pt after.
Heading style: Times New Roman, black, left aligned; first-level headings 12 pt bold; second-level headings 12 pt bold.
Caption style: Times New Roman, 10.5 pt, black; caption label may be bold if required.
Table style: Times New Roman, 9 pt, black; prefer clean three-line tables.
Required page order: Title page → Abstract and Keywords → Abbreviations → Main text → Acknowledgments/Funding/Declarations → References, unless journal requires otherwise.
Abstract word limit: 250 words.
Introduction target length: approximately 850–1050 words; 4–5 paragraphs.
Discussion target length: 2–3 non-uniform paragraphs per subsection; avoid fragmented AI-like subsections.
Conclusion target length: approximately 180–250 words.
Required sections: Title page, Abstract, Keywords, Abbreviations if needed, Introduction, Materials and methods, Results, Discussion, Conclusions, References, data and declaration statements as required.
Forbidden wording: unsupported “first study,” “proves,” “guarantees,” “universal solution,” broad carbon sequestration claims without stock/time evidence.
Preferred terminology: stock-based narrative; use concentration only for measured or predicted mass fraction and source-data description.
Key variables: SOC, TN, BD, Cstock, Nstock, RF, RMSE, MAE, R².
Key units: Mg m⁻³, g kg⁻¹, mg kg⁻¹, kg C m⁻², Mg C ha⁻¹, kg N m⁻², Mg N ha⁻¹, Pg C, Tg N, km².
Special equations:
  Layer-scale ratio: R_{i,l} = Cstock_{i,l} / Nstock_{i,l}
  Profile-scale ratio: R_{i,0–100} = sum_l Cstock_{i,l} / sum_l Nstock_{i,l}
  Stock-weighted group ratio: R_{G,l,stock} = sum_{i in G}(Cstock_{i,l} × A_i) / sum_{i in G}(Nstock_{i,l} × A_i)
Figure rules: Figure labels, axis units, captions, and text references must use stock-based terminology when the figure shows stocks.
Table rules: Units in headers; stock and concentration columns clearly distinguished.
Output folder: versioned folder such as v01, v02, v03.
Output short names: clean.docx, track.docx, proof.pdf, gate.txt, log.txt.
Unresolved author decisions: target journal, final reference style, exact declaration wording, data availability wording, figure-source confirmation.
```

## 27. Recommended Agent Instruction Header

Use this header at the start of a manuscript revision request when possible:

```text
Please follow verbatim_sources/paper_rules.md and references/manuscript_structure_blueprint.md.

Use the current Project Profile unless I provide an updated one.
Do not overwrite original files.
Use short output names inside the next available version folder, such as v01 or v02.
Preserve scientific values, result direction, p values, figure/table numbers, units, and references unless I explicitly request scientific revision.
If a journal rule is unknown, do not invent it. Use default Core Rules and report the uncertainty.
Produce clean.docx, track.docx if requested, proof.pdf if possible, gate.txt, and log.txt.
```
