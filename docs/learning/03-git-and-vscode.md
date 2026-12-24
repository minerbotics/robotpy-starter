# 3. Set up the team project and learn Git

[← Previous: 2](02-intermediate-python.md) | [Learning path](README.md) | [Next: 4 →](04-robot-programming.md)

**Goal:** Get a working local copy that you can edit without changing everyone else's work.

Git tracks changes in files on your laptop. GitHub hosts the team's repository. A clone is your own local copy; a branch is a separate line of work; a commit is a recorded change; a pull request asks the team to review and merge your branch. GitHub Actions runs automated checks.

## Setup

1. Install [Git](https://git-scm.com/downloads). Have a mentor confirm your GitHub access and the correct season repository. The reusable starter is [minerbotics/robotpy-starter](https://github.com/minerbotics/robotpy-starter), but during the season you may be using a repository created from it.

2. In standard VS Code, open the Command Palette (Ctrl+Shift+P on Windows, Cmd+Shift+P on Mac), choose Git: Clone, paste the repository URL, pick a destination folder, and open the cloned folder. Alternatively use `git clone <repository-url>` in a terminal, then open the folder.

3. Install the recommended extensions; VS Code normally prompts when opening the project.

4. Open a terminal in the repository root (the folder containing `robot.py`, `pyproject.toml` and `scripts/dev.py`). Run the appropriate setup command below. On Windows follow the [WPILib Python installation guide](https://docs.wpilib.org/en/stable/docs/zero-to-robot/step-2/python-setup.html) for system prerequisites, with the correct 2026 baseline and mentor guidance.

Windows:

```powershell
py -3.14 scripts/dev.py setup
```

Mac:

```bash
python3.14 scripts/dev.py setup
```

5. Choose Python: Select Interpreter from the Command Palette. Select the interpreter in the project's `.venv`. On Windows it is `.venv\Scripts\python.exe`; on Mac `.venv/bin/python`.

6. Run Tasks: Run Task → Robot: Check everything, or run the equivalent command: `py -3.14 scripts/dev.py check` on Windows; `python3.14 scripts/dev.py check` on Mac. It should lint and test the project.

You can also launch Tasks: Run Task → Robot: Setup desktop environment for step 4. Do not select Robot: Sync controller dependencies for desktop setup.

The virtual environment is a folder containing the Python packages for this particular project. Do not upgrade dependencies separately, use administrator privileges for project setup, or disable security checks. Ask a mentor if setup fails. The team's [getting-started.md](../getting-started.md) contains additional setup and Mac troubleshooting. Do not use the WPILib deployment workflow or connect to hardware for this exercise.

This repository is on the 2026 desktop software baseline while we prepare for 2027. Use the repository's setup directions, not a newer season's example install commands.

## Practice Git before changing the robot

Open [GitHub's Hello World tutorial](https://docs.github.com/en/get-started/using-github/hello-world) or the interactive [Introduction to GitHub exercise](https://github.com/skills/introduction-to-github) if you have no experience. Follow team and school account policies; keep any practice repository private unless you have permission to make it public.

In a practice repository, use the Source Control panel in VS Code to change a README, inspect the diff, stage the change and commit it. Open a practice pull request. For terminal users, the corresponding workflow is as follows, starting from a clean main branch:

```bash
git switch main
git pull
git switch -c practice/readme
git status
git add README.md
git diff --staged
git commit -m "docs: practice editing the README"
git push -u origin practice/readme
```

Open GitHub, choose Compare & pull request, provide a description and request review.

Never commit credentials, tokens, private student information, `.venv`, logs, or local machine-specific paths. Do not force-push, discard a teammate's work or merge without required review. Stop and ask for help if a conflict occurs.

**Checkpoint:** Clone the actual team project, successfully run checks, and demonstrate the difference between a branch, a commit and a pull request in a practice repository.

---

[← Previous: 2](02-intermediate-python.md) | [Learning path](README.md) | [Next: 4 →](04-robot-programming.md)
