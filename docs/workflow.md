# Team workflow

New students: follow the [first contribution lesson](learning/08-first-contribution.md)
for a step-by-step version of this workflow.

GitHub Projects: Backlog, Ready, In progress, Review, Done.
Students own issues and explain changes; AI assists. Use the mentor agent to plan,
normal agent mode for approved small edits, and reviewer for a second opinion.
Students review peers; mentor approves hardware/safety/control changes.
After both CI jobs run green, configure main branch protection manually: require
PR, human approval and both Checks jobs. CI must never deploy. Document actual
hardware values separately and record decisions in small PRs.

2027 migration and vision/auto features are separate from this first tooling PR.
