# Quick troubleshooting

**I can't run Python.** Check you're in the right folder, installed the correct Python version and selected the project's interpreter. On Windows try `py -3.14 --version` and `git --version`. On macOS try `python3.14 --version`. Ask a mentor about the exact setup error.

**My imports are yellow or underlined.** Check that the selected interpreter is inside `.venv`. Reload VS Code after selecting it. If the code runs but the warning remains, follow the language-server troubleshooting in [getting-started.md](../getting-started.md).

**Simulation is just a lot of menus.** Open Robot State, Joysticks, System Joysticks and NetworkTables → Pose. See Step 5. Start disabled and resize hidden panels.

**The robot doesn't move.** Check that you're running desktop simulation, the correct mode is selected, the proper joystick is assigned to slot 0, and the correct auto is selected when in Autonomous. Look at the terminal for errors.

**GitHub says a check is queued.** It may be waiting for an available GitHub runner; queued is not a code failure. Wait for the checks or ask a mentor if they don't start.

**I'm stuck.** Tell your teammate or mentor: what you were trying to do, what you expected, what actually happened, the exact error and what you already tried. Show your code or share a screenshot without private information. It's normal not to know the answer yet.

See also [setup and macOS troubleshooting](../getting-started.md).

[Back to learning path](README.md)
