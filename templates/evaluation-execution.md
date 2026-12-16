# Evaluation execution notes

Main-agent record for exceptions. Routine dispatch, validation and outcome live in the [evaluation round records](README.md#evaluation-round-records).

- Record the round, ruleset ID, failure or question, main agent's response, and any required decision.
- Record actual model and effort if the launch runtime reports them. Record any launch failure.
- Record new source and context bindings and the exact follow-up when reading scope changes. Preserve earlier contexts and reviews.
- Ground requests for reconsideration in a specific passage, rule, or inconsistency. Evaluator supplies the judgment. Author resolves consequential scientific disagreements.
