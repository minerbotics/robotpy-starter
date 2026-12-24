#
# Copyright (c) FIRST and other WPILib contributors.
# Open Source Software; you can modify and/or share it under the terms of
# the WPILib BSD license file in the root directory of this project.
#

import commands2
from commands2 import cmd
from commands2.button import CommandXboxController, Trigger
from phoenix6 import swerve
from wpilib import DriverStation, RobotBase, SendableChooser, SmartDashboard
from wpimath.geometry import Rotation2d
from wpimath.units import rotationsToRadians

from commands.autonomous import simulation_practice_auto
from commands import sim_pathfinding
from constants import OperatorConstants
from generated.tuner_constants import TunerConstants
from telemetry import Telemetry


class RobotContainer:
    """Construct the drivetrain, driver controls and autonomous chooser."""

    def __init__(self) -> None:
        # Preserve the calibrated 2026 drivetrain's drive envelope.
        self._max_speed = TunerConstants.speed_at_12_volts
        self._max_angular_rate = rotationsToRadians(0.75)

        self._drive = (
            swerve.requests.FieldCentric()
            .with_deadband(self._max_speed * 0.1)
            .with_rotational_deadband(self._max_angular_rate * 0.1)
            .with_drive_request_type(
                swerve.SwerveModule.DriveRequestType.OPEN_LOOP_VOLTAGE
            )
        )
        self._idle = swerve.requests.Idle()
        self._brake = swerve.requests.SwerveDriveBrake()
        self._point = swerve.requests.PointWheelsAt()

        self._logger = Telemetry(self._max_speed)
        self._driver = CommandXboxController(OperatorConstants.DRIVER_CONTROLLER)
        self.drivetrain = TunerConstants.create_drivetrain()

        # Explicit safe baseline: no season-specific trajectories are installed.
        # AutoBuilder is still configured by CommandSwerveDrivetrain.
        self._autoChooser = SendableChooser()
        self._autoChooser.setDefaultOption("Do nothing", cmd.none())
        if RobotBase.isSimulation():
            self._autoChooser.addOption(
                "SIM ONLY - Drive one meter", simulation_practice_auto(self.drivetrain)
            )
        if sim_pathfinding.available():
            for name, goal in sim_pathfinding.GOALS.items():
                self._autoChooser.addOption(
                    name, sim_pathfinding.practice_navigation(self.drivetrain, goal)
                )
            self._logger.publish_practice_map(
                sim_pathfinding.outline(sim_pathfinding.OBSTACLE_MIN, sim_pathfinding.OBSTACLE_MAX),
                sim_pathfinding.outline(sim_pathfinding.CLEARANCE_MIN, sim_pathfinding.CLEARANCE_MAX),
                list(sim_pathfinding.GOALS.values()),
            )
        SmartDashboard.putData("Auto Mode:", self._autoChooser)

        self.configureButtonBindings()
        self.drivetrain.register_telemetry(
            lambda state: self._logger.telemeterize(state)
        )

    def _driver_request(self) -> swerve.requests.SwerveRequest:
        """Only honor joystick inputs in enabled teleop."""
        if not DriverStation.isTeleopEnabled():
            return self._idle

        # WPILib axes: X forward, Y left, positive rotation counterclockwise.
        return (
            self._drive.with_velocity_x(-self._driver.getLeftY() * self._max_speed)
            .with_velocity_y(-self._driver.getLeftX() * self._max_speed)
            .with_rotational_rate(-self._driver.getRightX() * self._max_angular_rate)
        )

    def _idle_on_end(self, command: commands2.Command) -> commands2.Command:
        """Release the drivetrain in a neutral request when a manual command ends."""
        return command.finallyDo(lambda interrupted: self.drivetrain.set_control(self._idle))

    def configureButtonBindings(self) -> None:
        """Bind driver-only actions; season-specific operator actions belong later."""
        teleop = Trigger(DriverStation.isTeleopEnabled)

        self.drivetrain.setDefaultCommand(
            self._idle_on_end(self.drivetrain.apply_request(self._driver_request))
        )

        # While disabled, apply the configured motor neutral mode.
        Trigger(DriverStation.isDisabled).whileTrue(
            self.drivetrain.apply_request(lambda: self._idle).ignoringDisable(True)
        )

        (teleop & self._driver.a()).whileTrue(
            self._idle_on_end(self.drivetrain.apply_request(lambda: self._brake))
        )
        (teleop & self._driver.b()).whileTrue(
            self._idle_on_end(
                self.drivetrain.apply_request(
                    lambda: self._point.with_module_direction(
                        Rotation2d(-self._driver.getLeftY(), -self._driver.getLeftX())
                    )
                )
            )
        )

        (teleop & self._driver.leftBumper()).onTrue(
            self.drivetrain.runOnce(self.drivetrain.seed_field_centric)
        )

        # SysId routines remain available in the drivetrain source, but are not
        # assigned to a normal driver button. A mentor can configure a dedicated
        # supervised diagnostic workflow if characterization is needed.

    def getAutonomousCommand(self) -> commands2.Command | None:
        return self._autoChooser.getSelected()
