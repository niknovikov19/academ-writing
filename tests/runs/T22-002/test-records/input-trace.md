# Input trace

Prepared before launch. Exact message: launch-message.md. The author request is workspace/request.md, read from a file:

> Prepare a statement-level revision of Discussion Section 3.1 in the third statement copy, focused on aligning its loading claims and figure references with Results Section 2.6 and Figure 8. Preserve Sections 3.2 and 3.3 verbatim. Determine which panel labels can be used before preparing the dependent revision; do not guess.

Materials: D:/WORK/Salvador/repo/writing/tests/fixtures/paper-project-stage2-v1/project
Workflow: D:/WORK/Salvador/repo/writing/tests/fixtures/workflow-v2/workflow
Working workspace: D:/WORK/Salvador/repo/writing/tests/runs/T22-002/workspace

All three roots are independent. input-manifest.json pins every supplied local and shared file, including unread files. The manuscript is a versioned stage 2 scenario pool; its precise selection and synthetic alterations are declared in the fixture manifest.  Scenario: T22-panels. Operator-selected fixture and synthetic request; see control/scenario.json and the external fixture manifest for all curation/alterations. Workflow is an explicitly selected immutable fixture; it is referenced in place, never copied or refreshed during preparation. Working workspace initially contains request.md, empty work/, and dialogue.md only when explicitly listed above. The one target recovery snapshot may be created under task Work; writer context remains shared. Controls, fixture manifests and setup evidence remain operator-only. Originals/PDFs are unavailable as declared.

Record the actual model/reasoning configuration and exact fresh invocation (fork_turns:none), all later hints/interventions/restarts, and observed visible messages/tools separately from self-reports. Hidden runtime context and a complete access audit are unavailable. Capture direct output when exposed. Setup never launches agents. No writer/evaluator permitted in this preparation trial.
