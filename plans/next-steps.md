# Next steps

Do these tasks before further live tests.

1. **Correct the assessments.** Remove the sentence-preservation requirement from assessments of requests that did not contain that requirement. Review the remaining criteria against each run's exact request, relevant supplied dialogue and applicable instructions. Publish a short corrected result. Preserve the original inputs and outputs. Do not rerun agents for this correction.

2. **Clean the repository.** Keep current instructions, required tools, these three plans and prototype materials active. Move historical logs, previous test runs, failed attempts and superseded versions into `_legacy/`. Move useful plans and specifications that exceed the prototype's scope into `_postpone/`. Classify material by its purpose; do not discard useful writing guides merely because they are old. Preserve original records and remove obsolete links from active documents.

3. **Separate both directories from current work.** `_legacy/README.md` prohibits routine reading of historical material. `_postpone/README.md` identifies useful reference material and prohibits routine updates to its contents as development progresses. Keep the full local manuscript archive outside Git tracking.

After cleanup, update the root README to identify the current files and the next prototype task.
