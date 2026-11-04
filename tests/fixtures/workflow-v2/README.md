# Shared workflow fixture

workflow/ contains the reusable instructions, templates and main-agent utilities. Runs reference this directory in place outside their working workspace. manifest.json and this fixture description are operator-only. Preparation never copies or refreshes the workflow. To test changed instructions/tools, explicitly curate a new version and select it during preparation. Each run records the selected path and every file identity, including unread files. Historical runs keep their supplied copies and original layouts.
