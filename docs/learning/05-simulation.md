# 5. Drive the simulated robot

[← Previous: 4](04-robot-programming.md) | [Learning path](README.md) | [Next: 6 →](06-autonomous.md)

**Goal:** Run the actual robot code on your laptop and see its behavior, without touching the physical robot.

1. Open the repository in VS Code, run Tasks: Run Task → Robot: Simulate (or use `py -3.14 scripts/dev.py sim` on Windows).

2. In the WPILib Simulation GUI, leave Robot State set to Disabled.

3. Under NetworkTables, open Pose. The robot is drawn as a small shape and may initially be at a corner of the field.

4. For a USB controller, find System Joysticks and assign it to joystick slot 0 in Joysticks. Use Map gamepad as needed. For a keyboard, the starter includes a Keyboard 0 assignment; if it is missing, drag Keyboard 0 into slot 0 while disabled. Expand or resize the Joysticks panel if there is not enough room.

5. Use DS → Keyboard 0 Settings to inspect the key mappings. The starter's default keyboard mapping uses WASD for axes 0 and 1; the Xbox rotation input is axis 4, so if necessary set at least five axes and map axis 4 to a convenient pair such as Q/E, with return-to-center decay. The simulator may save keyboard changes in the tracked `simgui-ds.json`; inspect your diff and do not include local joystick preferences in unrelated PRs. Click inside the simulator before using keyboard controls.

6. Switch Robot State to Teleoperated. Move with the left stick or WASD, rotate with the right stick X or your configured rotation keys, and observe the Pose window. A (hold) brakes; B (hold) points the wheels toward the left stick; left bumper reseeds field-centric heading (on a controller).

7. Switch back to Disabled. The robot should stop receiving drive requests. Close the simulator when finished.

**Read:** [WPILib simulation GUI with screenshots](https://docs.wpilib.org/en/stable/docs/software/wpilib-tools/robot-simulation/simulation-gui.html). Our project uses the team's RobotPy simulation task rather than the Java/C++ launch procedure in some WPILib examples.

## See data using AdvantageScope

WPILib Simulation GUI acts like a virtual Driver Station. AdvantageScope is a visualization tool for robot telemetry (measurements and state published as data). Install it through the season-matched WPILib tools or see the [AdvantageScope documentation](https://docs.advantagescope.org/).

1. Open AdvantageScope with the simulator running. On Windows, look in the Start menu or the season's WPILib tools. On macOS with the WPILib 2026 installation, you can run `open "$HOME/wpilib/2026/advantagescope/AdvantageScope (WPILib).app"` in a terminal. From File, select Connect to Simulator. Menu wording can vary by installed version.

2. Add a 2D Field tab, and choose an evergreen field if the season is unknown.

3. In the NetworkTables tree, drag `/DriveState/Pose` into the Poses list and use the Robot display type.

4. Add a Swerve tab. Try adding `/DriveState/ModuleStates` (measured) and `/DriveState/ModuleTargets` (requested). Notice the difference.

5. Return to Disabled when finished.

**Read:** [AdvantageScope robot visualization tutorial](https://docs.advantagescope.org/tutorials/to-the-field/). [What is NetworkTables?](https://docs.wpilib.org/en/latest/docs/software/networktables/networktables-intro.html).

**Watch:** [Team 6328's FRC Data Logging and Visualization conference](https://www.youtube.com/watch?v=ZMxTRgryrvE); start at 6:57 for the AdvantageScope introduction. This explains why telemetry is useful; its software setup differs from ours.

**Checkpoint:** Drive forward, sideways and rotate in simulation. Show the robot's position in AdvantageScope, identify at least one telemetry topic and demonstrate stopping by disabling. Explain why simulator success alone cannot prove physical robot safety.

---

[← Previous: 4](04-robot-programming.md) | [Learning path](README.md) | [Next: 6 →](06-autonomous.md)
