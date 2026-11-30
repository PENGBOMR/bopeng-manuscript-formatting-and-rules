# Manuscript Style and Writing Rules

This document defines the required formatting, structure, paragraphing, word-count control, and writing logic for the manuscript. All future revisions must follow this document unless the user explicitly gives a newer instruction. Do not silently change these rules.

## 1. Overall principle

The manuscript should read like a polished scientific paper, not like an AI-generated outline. Avoid excessive fragmentation, over-numbering, short isolated paragraphs, and mechanical transitions. The writing should be coherent, compact, and journal-ready. Paragraphs should be relatively full and logically connected. Do not split one idea into many small paragraphs unless there is a clear scientific or structural reason.

When a manuscript addresses **soil carbon and nitrogen stocks** rather than merely concentrations (illustrative example domain: regional soil organic carbon and total nitrogen synthesis using stock-based ratios such as `Cstock:Nstock`), keep the narrative stock-based where appropriate. Concentration-based descriptions should only be retained when they are truly necessary for methods, source data description, or comparison with previous studies.

## 2. Page setup

Use the following page settings for the final Word manuscript:

* Paper size: Letter.
* Top margin: approximately 72 pt.
* Bottom margin: approximately 72 pt.
* Left margin: approximately 90 pt.
* Right margin: approximately 90 pt.
* All text should be black.
* Do not use colored fonts in the main manuscript, tables, captions, or references unless the user explicitly requests it.
* Do not leave hidden formatting from previous versions, such as Calibri headings, colored text, inconsistent font sizes, or excessive paragraph spacing.

## 3. Font rules

Use **Times New Roman** throughout the manuscript unless a journal template explicitly requires otherwise.

### 3.1 Main body text

* Font: Times New Roman.
* Size: 12 pt.
* Color: black.
* Weight: regular, not bold.
* Paragraph spacing: before 0 pt, after 0 pt.
* Line spacing: 18 pt.
* From the Introduction onward, use first-line indentation of approximately 18 pt.
* Do not use extra blank lines between normal body paragraphs.

### 3.2 Captions

Figure captions and table captions must follow these rules:

* Font: Times New Roman.
* Size: 10.5 pt.
* Color: black.
* Weight: regular, except for “Figure X.” or “Table X.” if the user or journal style requires bold.
* First-line indentation: 0 pt.
* Paragraph spacing: before 0 pt, after 0 pt.
* Line spacing: 18 pt.
* Captions should be concise but complete. They should explain the content of the figure or table without repeating the entire Results section.

### 3.3 Tables

All table text should follow these rules:

* Font: Times New Roman.
* Size: 9 pt.
* Color: black.
* Use regular weight unless a journal-style header requires bold.
* Avoid colored text.
* Prefer clean three-line-table style for manuscript tables.
* Do not use unnecessary vertical lines.
* Table notes should be concise and placed below the table.

### 3.4 Headings

All headings must be Times New Roman, black, and left-aligned.

First-level headings:

* Font: Times New Roman.
* Size: 12 pt.
* Weight: bold.
* Paragraph spacing: before 12 pt, after 6 pt.
* No first-line indentation.
* Examples: `1. Introduction`, `2. Materials and methods`, `3. Results`, `4. Discussion`, `5. Conclusions`.

Second-level headings:

* Font: Times New Roman.
* Size: 12 pt.
* Weight: bold.
* Paragraph spacing: before 6 pt, after 3 pt.
* No first-line indentation.
* Examples: `2.1 Study area`, `2.2 Data sources`, `4.1 Spatial patterns of regional soil carbon and nitrogen stocks`.

Third-level headings should be avoided unless truly necessary. If used, keep them Times New Roman, 12 pt, bold or italic according to journal style, and do not over-fragment the manuscript.

## 4. Special formatting exceptions

A small number of exceptions may be retained only if they already exist in the accepted clean manuscript style or are required by the journal:

* Abstract body may contain one paragraph with 12 pt spacing after the paragraph, if this is needed to separate it from keywords.
* The first item under Abbreviations may retain a line spacing of approximately 13.8 pt if it was inherited from the clean version and does not damage consistency.
* These exceptions should not be generalized to the whole manuscript.

If Codex detects inconsistent styles, it should normalize them according to the rules above unless the inconsistency is one of the approved exceptions.

## 5. Required manuscript structure

The manuscript should be organized in the following order.

### 5.1 Title page

The title page must be a separate page. It should contain:

* Manuscript title.
* Author names.
* Author affiliations.
* Corresponding author information if required.
* Any author notes required by the journal.

The title page should not contain the abstract, keywords, abbreviations, or main text.

### 5.2 Abstract and keywords page

The abstract and keywords must be placed on a separate page after the title page.

Abstract requirements:

* Maximum length: 250 words.
* Prefer one compact paragraph unless the journal requires structured subheadings.
* The abstract must be stock-based, not concentration-based.
* It should clearly state the background, knowledge gap, data/methods, major findings, and implications.
* Avoid vague claims such as “this study provides important insights” unless the specific insight is stated.
* Avoid excessive methodological detail.

Keywords:

* Place below the abstract.
* Use 5–7 keywords.
* Choose domain-specific indexing terms reflecting the core ecosystem, measured stocks or variables, and modeling method (for example: soil organic carbon, total nitrogen, soil stocks, carbon–nitrogen coupling, spatial modeling).
* Do not repeat too many words already in the title unless they are essential indexing terms.

### 5.3 Abbreviations page

The abbreviations section must start on a new page.

Rules:

* Keep abbreviation definitions concise and consistent.
* Use one abbreviation only if it is used repeatedly in the manuscript.
* Do not define an abbreviation that appears only once.
* Make sure abbreviations are consistent across the main text, tables, figures, captions, equations, and supplementary materials.
* Illustrative domain abbreviations include SOC, TN, BD, Cstock, Nstock, RF, RMSE, MAE, and R².

### 5.4 Main text

The main text starts after the abbreviations page. The recommended structure is:

1. Introduction
2. Materials and methods
3. Results
4. Discussion
5. Conclusions
6. References

Depending on journal style, “Materials and methods” may appear before or after Results, but do not change the order unless the user requests it.

## 6. Introduction writing rules

The Introduction should be approximately 1000–1200 words. This is a flexible range, but the Introduction should not be too short or excessively long.

The Introduction should contain about five paragraphs. Six paragraphs is acceptable only if the logic clearly requires it. Avoid more than six paragraphs.

Recommended paragraph logic (using a regional soil carbon–nitrogen stock synthesis as an illustrative example):

Paragraph 1: Broad background. Introduce the target ecosystem as a major reservoir for carbon and nitrogen storage, biogeochemical cycling, and climate regulation. Establish why soil carbon and nitrogen stocks matter at regional scales.

Paragraph 2: Current knowledge and limitation. Explain that previous studies often focus on concentrations, individual sites, shallow layers, or single elements, while regional stock-based carbon–nitrogen coupling remains insufficiently resolved.

Paragraph 3: Why stock-based analysis is necessary. Explain that concentrations alone can be misleading because soil bulk density, layer thickness, and ecosystem area determine the amount of carbon and nitrogen stored per unit area and across a region. This paragraph should clearly justify the transition from concentration narrative to stock narrative.

Paragraph 4: Methodological opportunity. Introduce the value of integrating field observations, literature-derived data, environmental covariates, and spatial prediction models to estimate soil bulk density, nitrogen stocks, carbon stocks, and stock-based coupling metrics across the study domain.

Paragraph 5: Knowledge gap and scientific questions. The final paragraph must clearly introduce the scientific problem and list the research questions or objectives. This paragraph should not be a generic “therefore, this study is important” ending. It must specify what the study tests, estimates, compares, or reveals.

The final paragraph of the Introduction should include 3–4 clear objectives, such as:

1. To develop spatially explicit estimates of soil bulk density, carbon stocks, nitrogen stocks, and stock-based carbon–nitrogen coupling across the target region.
2. To quantify how ecosystem type, soil depth, climate, soil properties, and spatial gradients shape carbon and nitrogen stocks.
3. To evaluate whether stock-based patterns differ from concentration-based interpretations.
4. To identify subregions or ecosystem types with strong or weak soil carbon–nitrogen coupling.

Do not write the Introduction as many short paragraphs. Do not use a bullet list in the final manuscript unless the journal allows it. Objectives should normally be written in prose.

## 7. Materials and methods writing rules

The Methods section should be precise, reproducible, and compact. It should not read like a software log.

Recommended subsections (illustrative spatial synthesis example):

* 2.1 Study area
* 2.2 Soil carbon, nitrogen, and bulk-density data compilation
* 2.3 Environmental covariates and spatial predictors
* 2.4 Depth harmonization and stock calculation
* 2.5 Machine-learning modelling and validation
* 2.6 Carbon–nitrogen coupling metrics
* 2.7 Statistical analysis and uncertainty assessment

Methods rules:

* Clearly distinguish observed concentrations, predicted concentrations, bulk density, layer thickness, area, density, and stock.
* Use stock formulas consistently.
* Define stock-based ratios explicitly (for example, `Cstock:Nstock`).
* For profile-scale ratios, calculate the ratio from summed carbon stock and summed nitrogen stock, not from the arithmetic mean of layer ratios.
* For group-level ratios, use area- and stock-weighted formulas.
* Avoid vague phrases such as “we used machine learning to analyze the data” without specifying model type, response variable, predictors, validation, and evaluation metrics.
* Use equation editor formatting in Word for final equations. In Markdown, write equations in LaTeX syntax so that the editing agent can later convert them correctly.

Illustrative stock-ratio formulas to format cleanly:

Layer-scale ratio:

```latex
R_{i,l} = \frac{C_{\mathrm{stock},i,l}}{N_{\mathrm{stock},i,l}}
```

Profile-scale ratio:

```latex
R_{i,0\text{–}100} = \frac{\sum_l C_{\mathrm{stock},i,l}}{\sum_l N_{\mathrm{stock},i,l}}
```

Stock-weighted group ratio:

```latex
R_{G,l,\mathrm{stock}} = \frac{\sum_{i \in G} C_{\mathrm{stock},i,l} \times A_i}{\sum_{i \in G} N_{\mathrm{stock},i,l} \times A_i}
```

where `i` is the grid cell, `l` is the soil layer, `G` is the aggregation group (such as biome, land-cover class, ecological zone, or region), and `A_i` is grid-cell area.

## 8. Results writing rules

The Results section should report findings without over-explaining mechanisms. Interpretation should be limited and saved mainly for the Discussion.

Results should be organized around the main figures and tables. Each subsection should correspond to a major result, not to every minor statistical output.

Recommended Results logic (illustrative synthesis example):

* 3.1 Model performance and spatial prediction reliability
* 3.2 Spatial patterns of bulk density, carbon stocks, and nitrogen stocks
* 3.3 Vertical distribution of carbon and nitrogen stocks
* 3.4 Differences among ecosystem types and ecological zones
* 3.5 Stock-based carbon–nitrogen coupling patterns

Results rules:

* Use exact values where available.
* Always report units.
* Avoid saying “significant” unless a statistical test supports it.
* Do not overuse “obviously,” “clearly,” or “remarkably.”
* Do not repeat the same number in the text, table, and figure caption unless necessary.
* When comparing concentration-based and stock-based patterns, explicitly state what changed and why stock-based interpretation is more reliable.

## 9. Discussion writing rules

Each Discussion subsection should contain no more than four paragraphs. This is important. The manuscript should not look fragmented or AI-generated.

Each Discussion subsection should be approximately 800–1200 words. This is flexible, but each subsection should be substantial enough to develop a complete scientific argument.

Recommended Discussion structure (illustrative synthesis example):

* 4.1 Why stock-based estimates change the interpretation of regional carbon and nitrogen patterns
* 4.2 Environmental controls on soil carbon and nitrogen stocks
* 4.3 Carbon–nitrogen coupling across ecosystem types, depths, and regions
* 4.4 Implications for ecosystem conservation, restoration, and regional carbon–nitrogen assessment
* 4.5 Uncertainty, limitations, and future work

If the Discussion becomes too long, merge related subsections rather than creating many small subsections.

Each Discussion subsection should follow this internal logic:

Paragraph 1: State the main finding and explain what it means scientifically.

Paragraph 2: Compare with previous studies and explain possible mechanisms.

Paragraph 3: Discuss spatial, ecological, or methodological implications.

Paragraph 4: Address uncertainty, limitation, or broader significance if needed.

Do not make every subsection exactly four paragraphs mechanically. Four is the maximum, not a requirement. Three strong paragraphs are often better than four weak ones.

The Discussion must avoid unsupported overclaiming. Do not claim national policy relevance, global generality, or mechanistic causality unless the data support it. Use careful wording such as “suggests,” “indicates,” “is consistent with,” or “may reflect” when causality is not directly tested.

## 10. Conclusions writing rules

The Conclusion should be approximately 200 words. It may be slightly longer if needed, but it should remain concise.

Conclusion rules:

* Do not simply repeat the abstract.
* Do not introduce new data, methods, or citations.
* Summarize the stock-based findings.
* State the major contribution of the study.
* End with a clear implication for regional carbon–nitrogen assessment, ecosystem management, or future large-scale mapping.
* Avoid exaggerated claims.

Recommended conclusion logic:

1. Restate the problem: concentration-based assessments are insufficient for evaluating regional soil carbon–nitrogen storage.
2. Summarize what this study quantified using stock-based estimates.
3. State the main spatial, vertical, or ecosystem-type pattern.
4. Explain the broader implication.

## 11. Reference formatting

References must use Times New Roman, black font.

Reference formatting rules:

* Use hanging indentation.
* Do not use first-line indentation for references.
* Keep paragraph spacing before 0 pt and after 0 pt unless the journal requires otherwise.
* Ensure all in-text citations have matching reference-list entries.
* Ensure all reference-list entries are cited in the text.
* Do not invent references.
* Do not silently change author names, years, journal names, volume numbers, page numbers, or DOI information.
* Journal names should be formatted consistently.
* Use en dashes for page ranges where appropriate.

## 12. Figure and table rules

Figures and tables should support the manuscript logic rather than merely display outputs.

Figure rules:

* Every figure must be cited in the main text in order.
* Figure captions should explain what the reader should see, but not repeat the full interpretation.
* Use consistent terminology: stock, density, concentration, carbon stock, nitrogen stock, and stock-based C:N ratio.
* If the figure shows stock-based results, do not describe it as concentration-based.
* Check that legends, axis labels, units, panel labels, and captions are consistent.

Table rules:

* Every table must be cited in the main text in order.
* Tables should be clean, compact, and formatted as three-line tables when possible.
* Table text size should be 9 pt.
* Units should appear in column headers where appropriate.
* Do not use colored text.
* Avoid excessive decimal places.
* Use consistent significant figures.

## 13. Units and terminology

Use units consistently throughout the manuscript.

Preferred unit style:

* Bulk density: `Mg m^{-3}`.
* Concentration: `g kg^{-1}`, `mg kg^{-1}`, or `%`.
* Soil organic carbon density or stock per area: `kg C m^{-2}`, `Mg C ha^{-1}`.
* Total nitrogen density or stock per area: `kg N m^{-2}`, `Mg N ha^{-1}`.
* National stock: Pg C or Tg N, depending on scale.
* Soil depth: cm.
* Area: `km^2` or ha.

Terminology rules:

* Use “stock” when referring to the amount stored per area or across a region.
* Use “concentration” only when referring to measured or predicted mass fraction, such as `g kg^{-1}`.
* Use “density” carefully. If referring to stock per unit area, define it clearly.
* Do not mix SOC concentration with SOC stock.
* Do not mix TN concentration with areal nitrogen stock density.
* Do not use “content,” “density,” and “stock” interchangeably.
* Any carbon–nitrogen stock ratio must be calculated and described consistently as a stock-based ratio unless otherwise specified.

## 14. Style and tone

The writing should be formal, scientific, and concise.

Avoid:

* Overly promotional language.
* Repeated phrases such as “it is worth noting that.”
* Too many short transition sentences.
* Mechanical AI-style paragraphing.
* Excessive bullet points in the final manuscript.
* Unsupported causal claims.
* Long sentences with unclear subjects.
* Repeating the same claim in Abstract, Introduction, Results, Discussion, and Conclusion without adding new information.

Prefer:

* Clear topic sentences.
* Strong logical transitions.
* Specific mechanisms.
* Stock-based interpretation.
* Careful comparison with previous studies.
* Compact but complete paragraphs.

## 15. Revision workflow for Codex

When revising the manuscript, Codex must follow this workflow:

1. Read this Markdown rule document first.
2. Read the latest clean manuscript.
3. Identify whether the requested revision affects formatting, scientific content, figures, tables, equations, references, or all of these.
4. Preserve a backup of the original file before modification.
5. Produce both a clean version and, when requested, a tracked-changes version.
6. Do not alter scientific values unless the user explicitly provides new values or asks for recalculation.
7. Do not invent missing data.
8. Do not add citations unless the source is provided or verified.
9. After revision, run a final check for formatting, numbering, cross-references, equations, figures, tables, references, and word counts.
10. Report exactly what was changed and what still needs manual confirmation.

## 16. Final quality-control checklist

Before producing the final manuscript, check the following:

* Title page is separate.
* Abstract and keywords are on a separate page.
* Abbreviations start on a new page.
* Main text starts after Abbreviations.
* All fonts are Times New Roman.
* All text is black.
* Main body text is 12 pt.
* Captions are 10.5 pt.
* Tables are 9 pt.
* Body paragraph spacing is before 0 pt and after 0 pt.
* Body line spacing is 18 pt.
* Body text from Introduction onward has first-line indentation of approximately 18 pt.
* First-level headings are 12 pt bold, before 12 pt, after 6 pt.
* Second-level headings are 12 pt bold, before 6 pt, after 3 pt.
* References use hanging indentation.
* Abstract is no more than 250 words.
* Introduction is approximately 1000–1200 words.
* Each Discussion subsection is no more than four paragraphs.
* Each major Discussion subsection is approximately 800–1200 words if scientifically appropriate.
* Conclusion is approximately 200 words.
* The manuscript narrative is stock-based rather than concentration-based.
* Equations are formatted correctly.
* Figure and table citations are in order.
* Units are consistent.
* References are complete and matched to in-text citations.
* No hidden Calibri headings remain.
* No colored text remains.
* No obvious AI-like fragmentation remains.
