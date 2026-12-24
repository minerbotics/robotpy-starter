# Minerbotics — FRC Team 4827

## Project
- RobotPy commands2, CTRE Phoenix 6, SDS MK5n swerve, PathPlanner, Limelight (planned).
- Read pyproject.toml and installed APIs before coding; do not guess versions.
- Read relevant docs/ and code only; prefer small, understandable changes.

## Architecture
- robot.py owns lifecycle/scheduler; robotcontainer.py constructs subsystems and binds commands.
- Subsystems own hardware. Prefer small command factories or commands for behavior.
- Follow existing conventions; constants.py for verified mechanism configuration.
- Preserve CTRE-generated swerve, including its simulation and AutoBuilder integration.
- generated/ and Tuner project files are generator-owned. Get mentor review for regeneration.
- Never invent CAN IDs, motor inversions, gear ratios, offsets, current limits or gains.
- Game-specific behaviors must stay separate from reusable drivetrain/vision code.
- deploy/pathplanner/ contains assets; verify their season and format.

## Student workflow
- Clarify task acceptance criteria, explain concepts, and propose incremental steps.
- Don't implement unrelated features or large refactors. Ask before adding dependencies.
- Explain how command requirements, completion, timeouts and interruption work.
- Test with simulation or fakes; run scripts/dev.py check and report actual outcomes.
- Have the student explain the change before opening a PR; keep a small, clear diff.

## Physical safety and review
- Never deploy, enable, actuate, update firmware or characterize physical hardware.
- Never weaken command requirements, interlocks, limits, or tests.
- Motor commands must stop or reach a documented safe state on interruption.
- Verify sensor failure handling, timebase/units and coordinate frames.
- Human mentor review and supervised hardware validation for hardware changes,
  motion control, pose fusion and autonomous behavior.
- Do not auto-approve commands, push, merge, or approve PRs. No credentials or
  private student information in Git or AI prompts.

## Commands
- scripts/dev.py setup: desktop .venv from pyproject.toml (no controller download).
- scripts/dev.py check: conservative Ruff checks, tooling tests, RobotPy tests.
- scripts/dev.py sim: desktop simulation; never connect to physical hardware.
- scripts/dev.py sync: mentor-approved dependency sync for the correct season.
- No deployment task is provided. Simulation success is not proof of hardware safety.
