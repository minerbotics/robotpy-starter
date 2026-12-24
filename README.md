# Minerbotics RobotPy starter

Reusable, game-independent swerve robot for FIRST Robotics Competition Team 4827,
derived from our [2026-Rebuilt robot](https://github.com/minerbotics/2026-Rebuilt).

## New to robot programming?

Start with the [student learning path](docs/learning/README.md). It takes you
from your first Python program to simulation, autonomous and your first pull
request. Skip steps when you can demonstrate their checkpoints.

## Current baseline

- RobotPy commands2 and CTRE Phoenix 6.
- SDS MK5n swerve drivetrain with Kraken motors; CTRE Tuner X generated framework.
- Field-centric driver controls, native odometry, telemetry and desktop simulation.
- PathPlanner AutoBuilder configured; autonomous defaults to **Do nothing**.
- No game-specific mechanisms, field navgrid, or competition autonomous paths.
- Simulation-only one-meter path and synthetic obstacle-navigation exercises.
- 2026 desktop dependency baseline; not yet migrated to 2027 Systemcore.

Drive calibration and PathPlanner robot settings are inherited from the 2026
robot and must be verified against each season's hardware before deployment.
This starter is intended for desktop simulation pending the migration and human
hardware validation.

## Driver controls (enabled teleop only)

| Control | Action |
| --- | --- |
| Left stick | Field-relative translation |
| Right stick X | Rotation |
| A (hold) | Swerve brake |
| B (hold) | Point wheels toward left stick |
| Left bumper | Seed field-centric heading |

The operator controller port is reserved. No normal driver SysId bindings.
Autonomous and disabled modes ignore manual joystick input.

## Development

- [Student quick start](docs/getting-started.md)
- [Team workflow](docs/workflow.md)
- [Architecture](docs/architecture.md)
- [Vision and autonomous roadmap](docs/vision-autonomous.md)

## Original 2026 contributors

[Foxwizarding](https://github.com/Foxwizarding) — Alexander/Alex  
[SamKirkum](https://github.com/SamKirkum) — Sam  
[Becapa](https://github.com/becapa) — Coach Michael
