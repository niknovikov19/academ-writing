# Generated writer brief

Do not fill this file by hand. Populate [writer-assignment.json](writer-assignment.json), then run:

```powershell
python tools/assignment.py build work/<task>/contexts/<context>/writer-assignment.json --workspace .
python tools/assignment.py check work/<task>/contexts/<context>/writer-assignment.json --workspace .
```

The tool generates assignment.md beside the record using format 0.4. Its fixed order is: text to revise, requested work, editing boundaries, expected output, then instructions/context. Common instructions have clear titles and shared references without descriptions. Manuscript context has short pointers in Start here and Consult as needed. Genuine conversation notes are labeled and placed beside the affected section. There is no default issues section.

Declare Materials and Work in the record. Input references are relative to Materials; the candidate destination is relative to Work. The brief prints these absolute folders once and labels references from those roots. Do not generate parent-directory navigation. The candidate file is manuscript text only; the consulted-source list and consequential notes return separately to the main agent.

Management issues remain required in the JSON's management-only state and block check/handoff when necessary. Removing the visible issues heading does not remove that gate. Keep technical anchors, digests, internal IDs, source-selection reasoning and test status outside default writer reading. Link shared instructions and annotations without copying or recomposing their text.

This generator is for writer assignments. Evaluator briefs still require a fixed candidate, an applicable profile, and an explicit allowed-source set; they do not use the writer's broader reading policy.
