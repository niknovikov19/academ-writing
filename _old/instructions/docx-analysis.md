# DOCX reading and analysis

Use these instructions when a task requires reading, extracting, inspecting, or modifying a DOCX file.

## 1. Read-only textual or scientific analysis

Use direct DOCX extraction by default.

- Read paragraphs, headings, styles, tables, captions, comments, hyperlinks, footnotes, endnotes, tracked changes, and other relevant structure directly from DOCX/OOXML.
- Prefer an existing focused helper, `python-docx`, or simple OOXML parsing.
- Do not open Microsoft Word, convert the DOCX to PDF, rasterize pages, or inspect every page visually for ordinary textual or scientific analysis.
- Do not build a general extraction framework when a simple direct read answers the question.
- Preserve document order and distinguish body text, captions, tables, notes, headers, and deleted content.
- When tracked changes exist, distinguish current text, insertions, and deletions rather than treating deleted text as ordinary prose.

A temporary custom script is appropriate only when repeated structured queries cannot be handled simply.

## 2. Figures

- Detect figures, drawings, captions, relationships, anchors, and embedded assets from the DOCX structure.
- Use captions and document order to locate likely relevant figures before extracting images.
- Extract and inspect only the figures needed for the task.
- Do not assume that DOCX structure provides exact Word page numbers.
- Render an individual page only when the relation among a figure, caption, and surrounding text cannot be determined reliably from document structure.

## 3. Rendering

Full-document rendering is appropriate only when:

- the task concerns layout, formatting, pagination, page breaks, or visual quality;
- exact rendered page numbers are required;
- direct extraction is incomplete or ambiguous;
- or a DOCX has been created or edited and the resulting document requires visual verification.

For read-only semantic analysis, direct extraction takes precedence over a generic render-and-inspect workflow.

## 4. Editing

- Preserve styles, numbering, cross-references, captions, fields, comments, tracked changes, and section structure unless the requested edit requires changing them.
- Make the smallest document-level change that implements the approved textual or formatting revision.
- Do not accept successful text extraction as proof that the edited DOCX renders correctly.
- After modifying a DOCX, render and inspect the affected pages and enough neighboring pages to detect layout spillover. Render the full document only when changes can alter pagination globally or the task requires full visual quality assurance.
- Keep the source document unchanged unless the user asks to replace it; otherwise write a clearly named revised copy.

## 5. Reporting

Describe the result at the document level. Mention extraction or rendering details only when they affect confidence, interpretation, or what the user must do next.

