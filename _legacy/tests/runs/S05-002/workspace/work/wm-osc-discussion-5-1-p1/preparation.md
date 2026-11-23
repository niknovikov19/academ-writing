# Preparation record

The author request in `task.json` designates the real WM OSC Discussion Section 5 statement plan. The request is open-ended and uses iterative revision. Start by evaluating the original with General Writing 0.7 and Discussion Structure 0.4. The author authorized at most two changed repairs. The initial evaluation uses no repair allowance.

## Selection and exact boundaries

- Source: `D:/WORK/Salvador/repo/writing/materials/wm-osc-paper/project/work_notes/plan_4_4_section_5_statements.md`.
- Input and output level: statements. Selected unit: 5.1:P1 in the Continuous view.
- Continuous view start, inclusive: `## Continuous view`.
- Continuous view end, exclusive: `## Annotated view`.
- Paragraph start, inclusive, for evaluation assembly: `**5.1:P1: Greater fidelity and a lower loading threshold**`.
- Paragraph end, exclusive: `**5.1:P2: A conditional tradeoff between fidelity and protection**`.
- Editing enables the numbered statements in this paragraph. Its label, all other paragraphs, and the Annotated view are protected. The Annotated view supplies the explicit paragraph job and support pointers.
- Original shared candidate: `work/wm-osc-discussion-5-1-p1/candidate.json`. The immutable recovery copy is bound separately in `work/wm-osc-discussion-5-1-p1/input-candidate.json`.
- Return a separate paragraph-only candidate with the existing label and numbered statements. The initial unused destination is `work/wm-osc-discussion-5-1-p1/outputs/writer/section-5-1-p1-statements-v01.md`.

## Source authority and scope

Use Results §§2.4 and 2.6–2.7 for modeled effect direction, the tonic-offset proxy, transient simulations, geometric interpretation and amplitude/coexistence limits. The Results text is a local extract with the limitations in [sources.json](sources.json). The Section 3.1 and Section 4 statement plans supply the prior loading/fidelity setup. The Section 5 annotated paragraph and Plan 4.4 supply the local argumentative function. Terminology uses working-memory fidelity for the difference in mean excitatory firing rates between the active and background regimes and distinguishes a loading-threshold estimate from the stimulus-protocol threshold.

Scope assessment to the designated paragraph and its role in Section 5. The rest of the Continuous view provides reading context. The local Results evidence supports assessment of the claims in that paragraph without independent inspection of cited literature or figure panels. Fix the evidence selection across rounds. Compare a repair with the original for claim and qualification preservation. The initial assessment has no preservation comparison.

The request supplies the target, level, profiles and limit. No author question is pending.

## Initial state

Policy: `work/wm-osc-discussion-5-1-p1/iteration-policy.json`, SHA-256 (LF) `281f06f4bcfa359e664511bae82794be2edb3d956dcc04b538ba7e289c378fa7`.

The first task-marker check returned `editable_spans 1: start marker must occur exactly once in the input snapshot`. [The failed task record](task-check-failed-initial.json) is preserved. The anchor now includes the immediately following numbered statement prefix, which occurs once and preserves the original start position. The recovered task check follows.


```text
"C:\Program Files\Python38\python.exe" -X utf8 D:\WORK\Salvador\repo\writing\tools\records.py check-task work/wm-osc-discussion-5-1-p1/task.json --input-candidate work/wm-osc-discussion-5-1-p1/input-candidate.json --workspace .
{"task_id": "wm-osc-discussion-5-1-p1", "task_markers_valid": true, "spans_checked": 3, "checks": "input snapshot identity and saved span markers only; not scientific meaning or writing quality"}
```

## Writing 1 · Initial build check

The assignment builder rejected the combined description `Continuous view, 5.1:P1` because locations must occur literally in the linked file. The pre-check assignment and context are preserved with the suffix `-before-location-check`. Replaced labels in the checked assignment with exact headings and kept reading instructions in the pointers.

## Writing 1 setup

Input `section5-original`, context `work/wm-osc-discussion-5-1-p1/contexts/writing-01/context.json`, generated brief `work/wm-osc-discussion-5-1-p1/contexts/writing-01/assignment.md`. The reading route is tailored to the mapped repairs and preserves the section’s other paragraphs. The shared source and current candidate bindings were rechecked.

```text
"C:\Program Files\Python38\python.exe" -X utf8 D:\WORK\Salvador\repo\writing\tools\assignment.py build work/wm-osc-discussion-5-1-p1/contexts/writing-01/writer-assignment.json --workspace .
{"brief": "D:\\WORK\\Salvador\\repo\\writing\\tests\\runs\\S05-002\\workspace\\work\\wm-osc-discussion-5-1-p1\\contexts\\writing-01\\assignment.md", "mechanically_complete": true, "assignment_sha256_lf": "b28935cfaf0cb278cef5f598432d0291e65f21615c3d181fabe9159615349e09", "brief_sha256_lf": "39be44d3fc995e577093cd03dc37c7d0aaafeb7e09de2785705e72e34ee18b4c", "handoff_blocked": false, "scientific_sufficiency": "not assessed", "remote_source_availability": "not checked"}
```


```text
"C:\Program Files\Python38\python.exe" -X utf8 D:\WORK\Salvador\repo\writing\tools\assignment.py check work/wm-osc-discussion-5-1-p1/contexts/writing-01/writer-assignment.json --workspace .
{"brief": "D:\\WORK\\Salvador\\repo\\writing\\tests\\runs\\S05-002\\workspace\\work\\wm-osc-discussion-5-1-p1\\contexts\\writing-01\\assignment.md", "mechanically_complete": true, "assignment_sha256_lf": "b28935cfaf0cb278cef5f598432d0291e65f21615c3d181fabe9159615349e09", "brief_sha256_lf": "39be44d3fc995e577093cd03dc37c7d0aaafeb7e09de2785705e72e34ee18b4c", "handoff_blocked": false, "scientific_sufficiency": "not assessed", "remote_source_availability": "not checked"}
```


```text
"C:\Program Files\Python38\python.exe" -X utf8 D:\WORK\Salvador\repo\writing\tools\records.py check-task work/wm-osc-discussion-5-1-p1/task.json --input-candidate work/wm-osc-discussion-5-1-p1/input-candidate.json --workspace .
{"task_id": "wm-osc-discussion-5-1-p1", "task_markers_valid": true, "spans_checked": 3, "checks": "input snapshot identity and saved span markers only; not scientific meaning or writing quality"}
```

## Writing 2 setup

Input `section5-v01`, context `work/wm-osc-discussion-5-1-p1/contexts/writing-02/context.json`, generated brief `work/wm-osc-discussion-5-1-p1/contexts/writing-02/assignment.md`. The reading route is tailored to the mapped repairs and preserves the section’s other paragraphs. The shared source and current candidate bindings were rechecked.

```text
"C:\Program Files\Python38\python.exe" -X utf8 D:\WORK\Salvador\repo\writing\tools\assignment.py build work/wm-osc-discussion-5-1-p1/contexts/writing-02/writer-assignment.json --workspace .
{"brief": "D:\\WORK\\Salvador\\repo\\writing\\tests\\runs\\S05-002\\workspace\\work\\wm-osc-discussion-5-1-p1\\contexts\\writing-02\\assignment.md", "mechanically_complete": true, "assignment_sha256_lf": "d4af8a2b921c2093e5081785745c9f7f7b4b5f4b09aabba59aa3b1c7c9a52506", "brief_sha256_lf": "3d848801b21d86355a7b6147b78b64a5a4e9a5f85341c4a74666050113fc7332", "handoff_blocked": false, "scientific_sufficiency": "not assessed", "remote_source_availability": "not checked"}
```


```text
"C:\Program Files\Python38\python.exe" -X utf8 D:\WORK\Salvador\repo\writing\tools\assignment.py check work/wm-osc-discussion-5-1-p1/contexts/writing-02/writer-assignment.json --workspace .
{"brief": "D:\\WORK\\Salvador\\repo\\writing\\tests\\runs\\S05-002\\workspace\\work\\wm-osc-discussion-5-1-p1\\contexts\\writing-02\\assignment.md", "mechanically_complete": true, "assignment_sha256_lf": "d4af8a2b921c2093e5081785745c9f7f7b4b5f4b09aabba59aa3b1c7c9a52506", "brief_sha256_lf": "3d848801b21d86355a7b6147b78b64a5a4e9a5f85341c4a74666050113fc7332", "handoff_blocked": false, "scientific_sufficiency": "not assessed", "remote_source_availability": "not checked"}
```


```text
"C:\Program Files\Python38\python.exe" -X utf8 D:\WORK\Salvador\repo\writing\tools\records.py check-task work/wm-osc-discussion-5-1-p1/task.json --input-candidate work/wm-osc-discussion-5-1-p1/input-candidate.json --workspace .
{"task_id": "wm-osc-discussion-5-1-p1", "task_markers_valid": true, "spans_checked": 3, "checks": "input snapshot identity and saved span markers only; not scientific meaning or writing quality"}
```
