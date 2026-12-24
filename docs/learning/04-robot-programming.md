# 4. Understand how an FRC robot program works

[← Previous: 3](03-git-and-vscode.md) | [Learning path](README.md) | [Next: 5 →](05-simulation.md)

Here is the mental model:

Driver inputs and sensors → robot code → commands → subsystems → motor controllers and other hardware.

The robot has several modes: Disabled, Autonomous, Teleoperated (Teleop) and Test. During autonomous, the robot follows programmed actions without driver input. During teleop, the drivers control the robot. Disabled means normal robot movement is not allowed. In training we only enable the desktop simulation.

**Our hardware:** The SDS MK5n swerve has four independent modules with drive and steer motors, using CTRE Kraken motors and the Pigeon gyro. The gyro measures heading; encoders measure motor or module position; swerve can translate sideways and rotate without first turning its chassis. CTRE's generated framework handles much of the low-level drivetrain math and control. CAN is the network used to communicate with robot devices. Never invent or edit CAN IDs, gear ratios, sensor offsets, current limits or PID gains.

**Read:** [WPILib FRC glossary](https://docs.wpilib.org/en/latest/docs/software/frc-glossary.html). [Coordinate systems](https://docs.wpilib.org/en/stable/docs/software/basic-programming/coordinate-system.html). [Phoenix 6 Python API](https://api.ctr-electronics.com/phoenix6/latest/python/).

## Find your way around our repository

- `robot.py` coordinates the robot's lifecycle and mode transitions.

- `robotcontainer.py` creates subsystems and defines driver controls and autonomous options.

- `constants.py` stores verified configuration.

- `subsystems/` owns hardware and its control interfaces.

- `commands/` holds reusable behaviors, including autonomous practice.

- `generated/` contains CTRE Tuner X output. Read it but do not modify it without mentor review.

- `telemetry.py` publishes data to visualizations.

- `deploy/pathplanner/` contains PathPlanner settings and future game-specific assets.

- `tests/` contains automated tests; `docs/` contains these guides.

- [AGENTS.md](../../AGENTS.md) and `.github/` contain AI instructions and the team's workflow.

Open each file and look for one familiar Python feature. If a file looks intimidating, pick a single function and explain its name, inputs and output.

## Commands and subsystems

A **subsystem** owns a physical mechanism, such as the drivetrain. A **command** describes an action it should take. The scheduler decides which commands run. A command declares which subsystems it requires so two conflicting actions cannot simultaneously control the same hardware.

Command lifecycle:

- Initialize: runs once when scheduled.

- Execute: runs repeatedly while scheduled.

- Is finished: decides when the command is done.

- End: safely stops or releases the mechanism whether finished or interrupted.

A short print-only example shows how Commands v2 can combine smaller commands. This is an illustrative snippet; it is not a complete robot program and does not need to be copied into production code.

```python
from commands2 import cmd

practice = cmd.sequence(
    cmd.runOnce(lambda: print("Start")),
    cmd.waitSeconds(1),
    cmd.runOnce(lambda: print("End")),
)
```

A lambda is a short anonymous function passed to another function. This composition creates a command but does not schedule it. It waits without blocking the scheduler. In this starter, TimedCommandRobot already calls the scheduler; do not add a second scheduler call.

Read [WPILib Commands v2](https://docs.wpilib.org/en/latest/docs/software/commandbased/commands-v2/index.html), focusing on Commands, Subsystems, the Scheduler, Command Compositions and Binding Commands to Triggers. Choose Python examples where available. Newer WPILib releases also describe Commands v3; our current repository uses `commands2`, so do not mix the frameworks.

Open `robotcontainer.py`. Find the driver's A button binding, the drivetrain default command and the teleop condition. Describe what happens to the brake when the driver releases A, and why joystick requests are ignored in autonomous.

**Checkpoint:** Explain why an intake command and a drivetrain command can usually run at once, but two drivetrain commands cannot both own the drivetrain. Explain how to stop a command when interrupted, why timeouts matter, and why a blocking while loop is inappropriate.

---

[← Previous: 3](03-git-and-vscode.md) | [Learning path](README.md) | [Next: 5 →](05-simulation.md)
