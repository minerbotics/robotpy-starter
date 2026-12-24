# Architecture

Game-independent 2026 desktop baseline for the 2027 starter: RobotPy commands2,
CTRE-generated swerve, native odometry, simulation loop, PathPlanner AutoBuilder
and telemetry. Migrate to 2027 Systemcore in a separate PR.

- robot.py: lifecycle; TimedCommandRobot already schedules commands periodically.
- robotcontainer.py: subsystem wiring, teleop-only controls and autonomous chooser.
- subsystems/: hardware ownership and command factories.
- generated/ and tuner project JSON: CTRE generator output/configuration.
- deploy/pathplanner/settings.json: inherited 2026 **robot** configuration. Validate
  all dimensions, mass, MOI, gearing and limits on new hardware.
- tests/: pyfrc disabled smoke test and manual-control mode regression.

The original fuel and elevator subsystems and field paths remain in the
[2026 repository](https://github.com/minerbotics/2026-Rebuilt), not in this starter.
Use the existing drivetrain, not a parallel implementation.

## Autonomous and field assets

AutoBuilder remains configured by the drivetrain; the explicit chooser defaults
to Do nothing. A simulation-only practice routine follows a one-meter path,
with fixed coordinates and timeout; see [Autonomous practice](autonomous-practice.md).
Two separate simulation-only navigation exercises inject padded synthetic
obstacles at runtime; they are not available if a season navgrid exists.
Joystick requests use Idle outside enabled teleop. No old paths
or navgrid remain. At kickoff create the new field assets and validate obstacle
geometry before adding/selecting autonomous routines. PathPlanner may fall back
to an empty/default navgrid when one is missing; this is **not** safe navigation
data. Do not enable competition pathfinding until the real season grid is verified.

To add autos, use AutoBuilder.buildAutoChooser() after creating the season's
autos directory and validating its contents, or register reviewed routines
explicitly in the chooser. Test in simulation before supervised hardware tests.

SysId routines remain in the generated drivetrain for future supervised diagnostic
configuration, but ordinary driver bindings do not expose them.
