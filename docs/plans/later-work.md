# Follow-ups that can wait

This list records follow-ups identified during test review. The current writing and evaluation cycle is described in the [main-agent procedure](../../instructions/workflow/main-agent.md).

- **Specify the test-assessment format.** Store the exact request and expected results in one test case. Require a source for every expectation: the request, applicable supplied instructions or relevant supplied dialogue. Give the assessor the same task inputs. Define how the assessor reports an unsupported expectation, missing evidence or a wrong result. Keep expected answers out of the tested agent's input.

- **Clarify writer assignments.** Put the current request and editing scope first. Exclude historical process notes from recommended reading unless a specific task requires them. If such a note is necessary, label its purpose and separate it from current directions. Do not infer an editing restriction from a report that someone edited or approved text. This work is not a prerequisite for the prototype.

- **Share repeated code between runs.** Identify common code in the generated preparation and verification scripts. Reuse helpers for hashes, recovery snapshots and consistent records. The main agent must retain responsibility for source selection and editing scope. This work can wait while tests remain minimal.

- **Address the observed read and tool errors.** Review oversized read batches, truncated output, incompatible Python calls and mistaken brief filenames. Change the relevant instructions or utilities where the saved evidence shows a recurring problem.

- **Guard the observed record omissions.** Check that task records contain evaluation-profile IDs, versions, paths and hashes. Save the exact sent launch text instead of regenerating it for the log. The existing task-marker check does not enforce either requirement.

- **Prevent the two First Repair setup retries.** Update [task setup](../../instructions/workflow/main-agent/task-setup.md) to retain the full original and bind edit markers to a verified Continuous-view excerpt before the first check when the same wording appears in both views. Update the [writer assignment procedure](../../instructions/workflow/main-agent/writer.md) to use a verbatim manuscript heading in `location` and put the view, paragraphs, and line range in the assignment title. Keep both validation checks. [First Repair run](../../tests/runs/shared-ruleset-first-repair/README.md)

- **Move the evaluator’s review contract out of the template README.** Assignment preparation uses the `## Review` heading in [templates/README.md](../../templates/README.md#review) to locate the contract, and the source reader checks the hash of the entire README. An unrelated documentation edit can invalidate a prepared assignment. Put the contract in a dedicated workflow file, point evaluator assignments to it, and link to it from the README.

Useful older plans and specifications belong in `_postpone/`. They retain other design work without creating a second active task list.
