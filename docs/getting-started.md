# Student quick start

New to programming? Start with the [student learning path](learning/README.md).
For step-by-step cloning and editor setup, see [Lesson 3](learning/03-git-and-vscode.md).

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
Follow [Autonomous practice](autonomous-practice.md) for your first simulated
autonomous run and AdvantageScope visualization.
Setup only installs desktop packages; the sync task is separate and should be run
with mentor approval against the correct release. No deployment task exists.

Choose an issue, branch from main, plan with Copilot, implement, test in simulation,
and open a PR. Use the read-only Robot Programming Mentor or Robot Code Reviewer
agents. Ask the mentor if an agent suggests a hardware change; don't upgrade
vendor or controller packages independently.

If the wrong Python version created .venv, rename it manually and rerun setup.

## macOS troubleshooting

For a Python.org installation, complete the certificate installation if RobotPy
reports missing SSL certificates:

```bash
open "/Applications/Python 3.14/Install Certificates.command"
```

If the official installer cannot write to the Python framework, run that same
installer with administrator privileges. Do not use sudo for project setup, sync
or tests and do not disable TLS verification.

Use an up-to-date standard VS Code, not an outdated WPILib-bundled version.
If imports succeed in the .venv terminal but Pylance marks them unresolved, first
select the actual .venv Python executable and reload. Where the Python Environments
integration supplies a folder instead of an executable, try disabling
`python.useEnvironmentsExtension` in user settings, reload and reselect the interpreter.
Do not commit a Mac-only executable path.
