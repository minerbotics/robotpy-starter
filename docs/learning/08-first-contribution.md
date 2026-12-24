# 8. Make your first real contribution

[← Previous: 7](07-vision.md) | [Learning path](README.md)

You do not need to know every part of our robot. Start with a small issue you understand and finish it well.

Good first issues:

- Fix a confusing or missing step in the student guides.

- Add or improve a desktop-only automated test.

- Add an explanation of one dashboard topic.

- Modify a simulation-only practice exercise with an agreed acceptance test.

- Write a read-only investigation of a subsystem or command for your teammates.

Process:

1. Pick a Ready issue in the team's GitHub board. Ask the issue owner or mentor if its scope is unclear. Describe what the issue expects and how you will test it.

2. Update your local main branch and create a new branch named for the work. Never edit main directly.

3. Read [AGENTS.md](../../AGENTS.md), the relevant documentation and only the code you need. Predict what behavior will change.

4. Make one small change, test it, and inspect the Source Control diff. Do not make unrelated edits.

5. Run `py -3.14 scripts/dev.py check` (Windows) or `python3.14 scripts/dev.py check` (Mac). If a check fails, read it, fix it and rerun. For robot behavior, also test normal completion, interruption and disabled behavior in the simulator.

6. Commit the change with a descriptive message, push your branch, and open a pull request. Include the issue, what you changed, why, how you tested it and anything still uncertain.

7. Ask a teammate to review. Explain the change before merging. A mentor must review hardware, control, vision fusion and autonomous safety changes; never bypass checks. Let Windows and macOS CI complete.

**Checkpoint:** Open a small pull request with a clear test result, answer a reviewer's question in your own words, and explain how you know the change meets the issue's acceptance criteria.

## Using AI as a programming tutor

AI is helpful for explanations, debugging and reviewing changes. It can also confidently produce incorrect code. We want you to understand the solution, not merely get a green check.

Use the team's Robot Programming Mentor or Robot Code Reviewer agent where available. If your editor doesn't show a custom agent, use chat and explicitly ask for read-only guidance. Follow school, team and account rules. Never share credentials or private student information.

Try these prompts:

- "I'm new to Python. Explain what this function does line by line. Give me a hint, not the solution."

- "Quiz me on if statements and loops, one question at a time. Let me answer before correcting me."

- "Help me understand this traceback. Which line of my code is involved, and what should I try?"

- "Read AGENTS.md and explain how our robot schedules commands. Do not edit files."

- "Review this small diff against the issue. Check requirements, timeouts, interruption and simulation tests. Do not change code or approve the PR."

When using an agent to make an approved change, ask it to explain the plan first; review every diff; run tests yourself; be prepared to explain each line. Do not authorize deployment or changes to hardware settings, firmware or dependencies. If a suggestion looks unsafe or unexplained, stop and ask a mentor.

---

[← Previous: 7](07-vision.md) | [Learning path](README.md)
