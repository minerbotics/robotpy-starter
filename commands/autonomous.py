"""Simulation-only autonomous exercises using the existing CTRE AutoBuilder."""
import math

from commands2 import Command, cmd
from pathplannerlib.auto import AutoBuilder
from pathplannerlib.path import GoalEndState, IdealStartingState, PathConstraints, PathPlannerPath
from phoenix6 import swerve
from wpilib import DriverStation, RobotBase
from wpimath.geometry import Pose2d, Rotation2d

from subsystems.command_swerve_drivetrain import CommandSwerveDrivetrain

PRACTICE_START = Pose2d(2.0, 2.0, Rotation2d())
PRACTICE_GOAL = Pose2d(3.0, 2.0, Rotation2d())
PRACTICE_TIMEOUT = 5.0


def practice_path() -> PathPlannerPath:
    """A one-meter straight line in the fixed blue-origin coordinate frame."""
    path = PathPlannerPath(
        PathPlannerPath.waypointsFromPoses([PRACTICE_START, PRACTICE_GOAL]),
        PathConstraints(0.8, 0.8, math.pi / 2, math.pi),
        IdealStartingState(0.0, Rotation2d()),
        GoalEndState(0.0, Rotation2d()),
    )
    # The simulated exercise has fixed coordinates, regardless of DS alliance.
    path.preventFlipping = True
    return path


def simulation_practice_auto(drivetrain: CommandSwerveDrivetrain) -> Command:
    """Reset to a known simulation pose and follow a bounded practice path.

    This is not a competition auto: no pose reset or movement is permitted on
    real hardware. The composed command owns the drivetrain for its duration.
    """
    if not RobotBase.isSimulation():
        raise RuntimeError("The practice auto is simulation-only")

    idle = swerve.requests.Idle()
    return (
        cmd.sequence(
            drivetrain.runOnce(lambda: drivetrain.reset_pose(PRACTICE_START)),
            AutoBuilder.followPath(practice_path()),
        )
        .withTimeout(PRACTICE_TIMEOUT)
        .until(lambda: not DriverStation.isAutonomousEnabled())
        .finallyDo(lambda interrupted: drivetrain.set_control(idle))
        .withName("Simulation practice: drive one meter")
    )
