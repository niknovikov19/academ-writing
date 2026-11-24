# Revision handoff

After reading this file, send `REVISION.MD LOADED` as a standalone chat update before applying it. Send it again after a reload.

## Turn findings into an editing direction

**Input.** Use the reviewed version and validated reviews from one evaluation round. Entry point checks the repair limit and selects this operation. Use only findings supported by the review, assigned sources, and current author scope.

1. Main agent identifies repairs supported by those findings. Group duplicate findings while preserving separate reports. If a finding appears unsupported, ask its evaluator for clarification using [instructions/workflow/main-agent/evaluation.md](evaluation.md#receive-evaluator-results). Ask author about a consequential conflict or choice and wait before continuing dependent work.
2. Main agent names the exact statements or passages that need repair and describes the problem and intended change in plain language. Use this list as the writer's permissions for this pass. Keep other text in the input version fixed. Keep author scope, development level, and scientific constraints. Preserve the reasoning needed to carry out each repair. Treat suggested wording as optional unless author requested it.
3. Main agent records the exact reviewed version and maps each repair to its review and finding in `execution.md` or a linked management note. Preserve the author request. Keep review IDs, grades, and earlier rounds in task records.

**Output.** Pass the reviewed text, editing boundaries, and self-contained editing direction to [instructions/workflow/main-agent/writer.md](writer.md#prepare-writer-assignment). Use **evaluation found issues** as the writing reason. The writer procedure prepares a new context, checks and sends the assignment, and processes the return. The first repair to the original manuscript starts a fresh writer. Later repairs use the same live writer and target the latest checked revision in Work.

**Report.** Send `REPAIR_DIRECTION_PREPARED` in chat with the evaluation number, passage scope, and a short description of the supported repairs. Save the relevant review links for the final reply. The writer receives the editing direction and only the evidence needed for it.
