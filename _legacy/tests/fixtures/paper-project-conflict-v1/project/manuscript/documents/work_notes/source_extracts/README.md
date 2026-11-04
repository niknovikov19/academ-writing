# Discussion source extracts

This directory contains derived Markdown files for fast, selective retrieval during Discussion planning and drafting. The source DOCX and PDF remain authoritative.

## Files

- `Discussion_upd_4_text.md` is a paragraph-anchored extraction of `paper/Discussion_upd_4.docx`. It retains source order, heading levels, paragraph labels, ordinary prose, editorial material, list items, visible hyperlinks, and the separately styled Plan 4 mapping notes.
- `Results_clean_text.md` is a page-anchored extraction of Section 2 (Results) from `paper/Results_clean.pdf`. It begins where Section 2 starts on PDF page 9 and continues through page 26. Methods-only material on pages 1-9 is intentionally omitted to keep the retrieval layer focused on evidence used in the Discussion.
- `Results_clean_figure_index.md` maps current Figures 1-9 to their captions, panel content, Results pages, principal supported results, and expected numbering after the planned removal of analytic Figure 2.

## Provenance

- Extraction date: 2026-09-13
- Discussion source SHA-256: `4e731718af3fbc60e793b48c7b174a473d8b93835d943a731bc7ed977e7c34bf`
- Results source SHA-256: `2ab007783c28c3a48faab1039c11aeef4d02bf84f45de91b6f017a75fce7079c`
- Discussion extraction: 405 body paragraphs, comprising 383 nonempty and 22 empty paragraphs. The source contains 174 paragraphs in the `Plan 4 Mapping Note` style, 23 Heading 3 paragraphs, 12 Heading 2 paragraphs, one Heading 1 paragraph, two List Paragraph items, and no tables.
- Separate DOCX layers: no comment references, referenced footnotes, referenced endnotes, tracked insertions, or tracked deletions were found. The footnotes and endnotes package parts contain only Word's structural entries and are not reproduced as manuscript notes.
- Results extraction: 18 page-aware sections corresponding to PDF pages 9-26.

## Authority and use

- Use the extracts to locate candidate passages, figure discussions, and evidence relevant to the current Plan 4.4 paragraph.
- Treat `paper/Discussion_upd_4.docx` as a source reservoir, not as the narrative structure for the revised Discussion.
- Treat `paper/Results_clean.pdf` as the authority for analyses, figure content, exact symbols, equations, and supported claims.
- Return to the source document whenever an extraction defect or ambiguity could change scientific meaning.
- Do not use the extracts to infer that a planned analysis or figure renumbering has already been implemented.

## Known extraction limitations and source flags

- The PDF text layer sometimes loses spaces, typographic subscripts, superscripts, or precise mathematical layout. The Results extract conservatively retains page boundaries and may retain line breaks where reflow would risk changing content.
- Captions in the figure index are continuously reflowed and lightly normalized for broken spacing or symbols. Use the source PDF for exact typography.
- Page-spanning paragraphs remain split by explicit PDF-page markers. These markers make provenance visible but should not be interpreted as paragraph boundaries in the manuscript.
- The current PDF still contains the analytic-approximation branch and Figure 2, although their removal is planned.
- Figure 8 contains a source-level panel-label inconsistency. The Results body on page 23 and the labels inside the figure identify panel D for alpha-prevented loading and panel E for gamma-promoted loading. The caption identifies panels F and C, respectively. The figure index records this discrepancy explicitly.
- Figure 9 uses the older `robustness to distractors` framing. The accepted Discussion terminology describes panels A and B as loading-threshold measurements and reserves distractor protection or robustness for a conditional multi-population interpretation.
