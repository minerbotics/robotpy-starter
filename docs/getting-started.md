# Student quick start

Install the official 64-bit Python 3.14, Git and standard VS Code; install the
WPILib-required Windows VC++ redistributable on Windows. Check current WPILib
platform support. Python 3.14 is the proposed common desktop baseline, not a
controller runtime version.

Clone the repo, open its root in VS Code, and install recommended extensions.
Run in your terminal:

Windows (PowerShell)
```powershell
py -3.14 scripts/dev.py setup
```
macOS
```bash
python3.14 scripts/dev.py setup
```

Then select .venv via Python: Select Interpreter. Use Tasks: Run Task in VS Code
for simulation, testing, linting or checking everything. RobotPy's test runner
loads the pyfrc fixtures; generic pytest discovery is disabled initially.
Setup only installs desktop packages; the sync task is separate and should be run
with mentor approval against the correct release. No deployment task exists.

Choose an issue, branch from main, plan with Copilot, implement, test in simulation,
and open a PR. Use the read-only Robot Programming Mentor or Robot Code Reviewer
agents. Ask the mentor if an agent suggests a hardware change; don't upgrade
vendor or controller packages independently.

If the wrong Python version created .venv, rename it manually and rerun setup.
