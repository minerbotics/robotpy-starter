"""Synthetic desktop pathfinding exercise, never a competition navigation map."""
import math
from pathlib import Path

from commands2 import Command, cmd
from pathplannerlib.auto import AutoBuilder
from pathplannerlib.path import PathConstraints
from pathplannerlib.pathfinding import Pathfinding
from phoenix6 import swerve
from wpilib import DriverStation, RobotBase, SmartDashboard, getDeployDirectory
from wpimath.geometry import Pose2d, Rotation2d, Translation2d
from wpimath.kinematics import ChassisSpeeds

from subsystems.command_swerve_drivetrain import CommandSwerveDrivetrain

START = Pose2d(2.0, 3.5, Rotation2d())
GOALS = {
    "SIM ONLY - Navigate east": Pose2d(5.8, 3.5, Rotation2d()),
    "SIM ONLY - Navigate northeast": Pose2d(5.8, 5.5, Rotation2d()),
}
OBSTACLE_MIN = Translation2d(3.5, 3.0)
OBSTACLE_MAX = Translation2d(4.0, 4.0)
# Intentional practice clearance, not a measured robot geometry or safety limit.
PAD = 0.8
CLEARANCE_MIN = OBSTACLE_MIN - Translation2d(PAD, PAD)
CLEARANCE_MAX = OBSTACLE_MAX + Translation2d(PAD, PAD)
CONSTRAINTS = PathConstraints(1.0, 1.0, math.pi / 2, math.pi)
TIMEOUT = 12.0
ARRIVAL_TOLERANCE = 0.5
SETTLE_TIME = 0.35
RESULT_KEY = "Practice Navigation Result"


def available() -> bool:
    """Only practice in desktop simulation with no competition navgrid present."""
    return RobotBase.isSimulation() and not (
        Path(getDeployDirectory()) / "pathplanner" / "navgrid.json"
    ).exists()


def outline(lower: Translation2d, upper: Translation2d) -> list[Pose2d]:
    """Closed rectangle for AdvantageScope's trajectory display."""
    return [
        Pose2d(x, y, Rotation2d())
        for x, y in (
            (lower.X(), lower.Y()),
            (upper.X(), lower.Y()),
            (upper.X(), upper.Y()),
            (lower.X(), upper.Y()),
            (lower.X(), lower.Y()),
        )
    ]


def practice_navigation(drivetrain: CommandSwerveDrivetrain, goal: Pose2d) -> Command:
    """Navigate to one absolute practice destination around an inflated obstacle."""
    if not available():
        raise RuntimeError("Navigation practice requires simulation without a season navgrid")
    if goal not in GOALS.values():
        raise ValueError("Choose a defined practice destination")

    # Pathfinding uses its existing empty practice grid; inject a synthetic
    # padded obstacle explicitly. Never create a fake deploy/navgrid.json.
    navigate = AutoBuilder.pathfindToPose(goal, CONSTRAINTS, 0.0)
    # PathfindingCommand ends when the trajectory time elapses, not when
    # odometry is within tolerance. Allow one fresh obstacle-aware plan.
    retry = AutoBuilder.pathfindToPose(goal, CONSTRAINTS, 0.0)
    idle = swerve.requests.Idle()
    stopped = swerve.requests.ApplyRobotSpeeds().with_speeds(ChassisSpeeds())

    def at_goal() -> bool:
        return drivetrain.get_state().pose.translation().distance(goal.translation()) <= ARRIVAL_TOLERANCE

    def settle() -> Command:
        # Hold zero requested chassis speeds before measuring arrival. Do
        # not count on coasting across the tolerance boundary.
        return drivetrain.run(lambda: drivetrain.set_control(stopped)).withTimeout(SETTLE_TIME)

    def prepare() -> None:
        SmartDashboard.putString(RESULT_KEY, "Running")
        drivetrain.reset_pose(START)
        Pathfinding.setDynamicObstacles([(CLEARANCE_MIN, CLEARANCE_MAX)], START.translation())

    def finish(interrupted: bool) -> None:
        drivetrain.set_control(idle)
        Pathfinding.setDynamicObstacles([], drivetrain.get_state().pose.translation())
        if interrupted or not DriverStation.isAutonomousEnabled():
            result = "Cancelled"
        else:
            result = "Arrived" if at_goal() else "Not arrived"
        SmartDashboard.putString(RESULT_KEY, result)

    return (
        cmd.sequence(
            drivetrain.runOnce(prepare),
            navigate,
            settle(),
            cmd.either(cmd.none(), cmd.sequence(retry, settle()), at_goal),
        )
        .withTimeout(TIMEOUT)
        .until(lambda: not DriverStation.isAutonomousEnabled())
        .finallyDo(finish)
        .withName("Simulation navigation practice")
    )
