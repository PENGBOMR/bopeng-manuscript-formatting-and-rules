# Word Production and QA Standard

Use this reference when producing or auditing the final Word Response.

## 1. Non-Destructive Setup

- Hash authoritative inputs before work.
- Back up the active Response and any file authorized for replacement.
- Work in a new output/staging directory and never overwrite the prior accepted Response without an explicit replacement step.
- Treat manuscript, SI, figures, cover letter, and statistical freeze as read-only unless the task explicitly authorizes changes.
- After delivery, verify that frozen-source hashes are unchanged.

## 2. Word Template Preservation

Prefer copying the existing Response document and editing its response bodies. Preserve:

- reviewer ordering and headings;
- reviewer comment blocks;
- margins, headers/footers, paragraph spacing, and heading hierarchy;
- font, size, color, bold, italic, and quotation styles;
- existing metadata requirements.

Do not recreate the document from a blank file when an approved template exists.

When exact preservation matters, edit OOXML or use Word automation in a staging copy, then compare package parts and render the result. Avoid global style changes that can alter reviewer blocks or embedded visuals.

If no approved template exists, use a restrained default rather than inventing a decorative design:

- Times New Roman throughout;
- reviewer comments in black, bold, non-italic text;
- `Response:` in blue, bold text;
- author-response body in the same blue, regular text;
- manuscript/SI quotations in blue, 9 pt, italic text;
- 10–10.5 pt response body, ordinary margins, and compact professional spacing.

Keep all response-specific explanatory tables as standard three-line tables unless the journal requires another style: 1 pt top and bottom rules, a 0.75 pt header separator, no vertical rules, no internal body-row rules, white fill, and bold headers. Verify the rendered appearance because Word and WPS may encode visually identical borders differently.

## 3. Line Mapping

Line references must be derived from the current final clean manuscript after all text, formula, figure, table, and pagination changes are complete.

Recommended procedure:

1. Open the current clean manuscript in Microsoft Word.
2. Repaginate and export to PDF with continuous line numbering visible.
3. Confirm the displayed line sequence is continuous from 1 to the final line.
4. Build a token-to-line map from the rendered PDF.
5. Locate each exact quotation by unique beginning and ending tokens.
6. Patch only the label numbers when the quotation text remains exact.
7. If quotation text no longer matches, stop and report it; do not silently rewrite the quotation.
8. Revalidate every label after the final Word render.

Also recheck line numbers in opening summary tables, cover notes, response-specific tables, and prose references. Updating the 93 formal quotation labels while leaving the summary table stale is a failure.

## 4. Quotation Audit

Create a quotation audit with at least:

`Reviewer | CommentID | QuotationID | ResponseQuotation | SourceDocument | SourceLines | ExactMatch | Notes`

Required result: `ExactMatch = YES` for every block.

Audit rules:

- normalize only display whitespace for matching;
- do not normalize words, punctuation, signs, units, or numbers;
- record explicit ellipses and source ranges;
- distinguish manuscript quotations from SI quotations;
- require a unique source occurrence or document why a repeated passage is still unambiguous.

## 5. Line-Reference Audit

Create:

`Reviewer | CommentID | ReferencedLines | QuotedText | ActualSourceLines | Pass`

Required result: all `PASS`.

Do not infer line locations from paragraph numbers, XML positions, or a previous Word version. The rendered final clean manuscript is authoritative.

## 6. Claim-to-Evidence Audit

Create:

`Reviewer | CommentID | ClaimID | ResponseClaim | EvidenceDocument | EvidenceLocation | Supported | Notes`

Split compound claims when their components rely on different evidence. Required result: `Supported = YES` for every author-response claim.

Claims about what was removed or reframed must also be supported by the final manuscript, an authorized comparison with the original submission, or the reviewer comment.

## 7. Numeric Audit

Extract key numerical statements from author-response prose, quotations, response tables, and visual labels. Check each against the final manuscript/SI and authoritative statistical source.

Audit at least:

- sample sizes and experimental units;
- treatment amounts and cumulative inputs;
- sampling days and endpoint dates;
- point estimates;
- confidence-interval limits and CI method;
- omnibus and adjusted pairwise p values;
- sensitivity estimates;
- units, signs, precision, and directional-display conventions.

Do not recompute a frozen result. If a mismatch is found and manuscript editing is not authorized, report it rather than correcting the manuscript through the Response.

## 8. Visual Evidence Map

Create:

`Reviewer | CommentID | VisualType | FigureOrTable | Purpose | Repeated | Source | Pass`

Record insertion counts by figure and table. Confirm:

- source identity;
- correct revision/version;
- no stretching or clipping;
- readable labels at 100% page view;
- response-specific caption present;
- repetition count within the approved limit;
- visual relevance to that exact comment.

Binary hashes may change after Word compression. In that case use relationship tracing plus visual or pixel-content identity rather than declaring a false mismatch.

## 9. Reviewer-Block Integrity

Extract all final reviewer comment blocks and compare them with the authoritative reviewer source.

Required checks:

- count matches;
- order matches;
- wording matches exactly;
- no comments merged;
- no ellipses introduced;
- `Response:` boundaries occur after the complete comment.

## 10. Scientific-Boundary Scan

Scan author-response text separately from reviewer text for claims prohibited by the final design or manuscript. Build the term list from the project, but always include conceptual checks for:

- component, dose, factorial, synergy, or additivity claims unsupported by the design;
- causal temporal stages inferred from categorical dates;
- application-specific timing without verified dates;
- site-class generalization from named locations;
- long-term persistence or sequestration beyond the study period;
- demonstrated microbial, hydrological, chemical, or physical mechanisms when unmeasured;
- obsolete model terms, analyses, variables, titles, CI values, or treatment terminology;
- internal tool, agent, audit, code, and engineering-history language.

A simple keyword hit is not automatically a failure. Classify whether it occurs in reviewer text, an exact manuscript quotation, a removal explanation, or an active author claim.

## 11. Metadata and Revision State

Verify both OOXML and Microsoft Word behavior:

- creator and lastModifiedBy match the approved author;
- trackChanges setting is as required, normally OFF for a Response;
- revisions = 0;
- comments = 0;
- no unexpected document authors;
- document opens without repair prompts;
- embedded media and tables remain intact.

Saving in Word or WPS can change metadata and package representation. Recheck after the final save, not only in staging.

## 12. Render QA

Render with Microsoft Word and inspect every page. Check:

- reviewer headings are not orphaned;
- comments are not separated incoherently from `Response:`;
- quotation labels stay with their quotations;
- figures and captions are not split;
- tables do not overflow, clip, or split abnormally;
- figure text remains readable;
- no giant blank regions caused by keep settings;
- no blank pages;
- repeated visuals do not dominate the document;
- page count and word count are plausible for the response depth.

Also report author-written word or sentence counts by comment when the user has set per-comment depth requirements. Exclude reviewer text and manuscript/SI quotations from that count.

Use screenshots for pages with figures, dense tables, or suspicious whitespace. A document that opens successfully can still fail render QA.

## 13. Suggested QA Artifacts

For a substantial Response, produce:

- claim-to-evidence CSV;
- quotation audit CSV;
- line-reference audit CSV;
- numeric audit CSV;
- visual evidence map CSV;
- final QA Markdown report.

The final report should cover:

- reviewer coverage;
- Level A/B/C execution;
- word and page counts;
- quotation and line-reference accuracy;
- claim-to-evidence and numeric consistency;
- figure/table insertion counts;
- scientific-boundary scan;
- tone and repetition;
- render QA;
- metadata;
- source integrity;
- remaining evidence gaps.

## 14. Delivery Gate

Use `PASS` only when all mandatory audits pass. Prefer a bounded verdict such as:

- `RESPONSE PASS — READY FOR INDEPENDENT FINAL AUDIT`
- `RESPONSE NEEDS SPECIFIC FIXES`

Do not call a document ready to submit when the workflow explicitly requires an independent final audit or author read-through.

Report final paths, SHA256 hashes, page/word counts, audit totals, insertion counts, metadata status, source-hash mismatches, and unresolved evidence gaps. Then stop when the user requests a read-through checkpoint.
