# Architecture

2026 reference: RobotPy commands2, CTRE-generated swerve, native odometry,
simulation loop, PathPlanner AutoBuilder and telemetry. Preserve this foundation
while migrating to 2027 separately.
- robot.py: lifecycle and scheduler
- robotcontainer.py: wiring, command bindings and autonomous selection
- subsystems/: hardware ownership and command factories
- generated/: generator output (do not manually edit)
- deploy/pathplanner/: robot settings, navgrid and season-specific paths/autos
- tests/: pyfrc tests, currently a disabled smoke test

Fuel and elevator subsystems are 2026-specific examples, not 2027 requirements.
Use the existing drivetrain, not a parallel implementation.
