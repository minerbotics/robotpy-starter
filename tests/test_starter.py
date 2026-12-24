"""Desktop-only regression coverage for the game-independent robot."""
import pytest
from phoenix6 import swerve
from pathplannerlib.auto import AutoBuilder
from wpilib.simulation import DriverStationSim


@pytest.mark.filterwarnings("ignore")
def test_driver_controls_are_teleop_only(control, robot):
    with control.run_robot():
        DriverStationSim.setJoystickAxisCount(0, 6)
        DriverStationSim.setJoystickAxis(0, 1, -0.5)
        DriverStationSim.notifyNewData()
        control.step_timing(seconds=0.5, autonomous=True, enabled=False)

        container = robot.container
        assert AutoBuilder.isConfigured()
        assert isinstance(container._driver_request(), swerve.requests.Idle)
        assert container.getAutonomousCommand() is not None

        # A held joystick must not influence drivetrain requests in autonomous.
        control.step_timing(seconds=0.5, autonomous=True, enabled=True)
        assert isinstance(container._driver_request(), swerve.requests.Idle)

        control.step_timing(seconds=0.5, autonomous=False, enabled=True)
        request = container._driver_request()
        assert isinstance(request, swerve.requests.FieldCentric)
        assert request.velocity_x == pytest.approx(container._max_speed * 0.5)

        control.step_timing(seconds=0.5, autonomous=False, enabled=False)
        assert isinstance(container._driver_request(), swerve.requests.Idle)


def test_simulation_practice_auto(control, robot):
    from ntcore import NetworkTableInstance
    from wpilib.simulation import SendableChooserSim

    from commands.autonomous import PRACTICE_GOAL

    with control.run_robot():
        control.step_timing(seconds=0.5, autonomous=True, enabled=False)
        drivetrain = robot.container.drivetrain
        chooser = SendableChooserSim("/SmartDashboard/Auto Mode:/")
        chooser.setSelected("SIM ONLY - Drive one meter")
        assert NetworkTableInstance.getDefault().waitForListenerQueue(1.0)
        control.step_timing(seconds=0.2, autonomous=True, enabled=False)
        command = robot.container.getAutonomousCommand()
        assert drivetrain in command.getRequirements()

        # Exercise the real chooser and robot lifecycle, not just the factory.
        control.step_timing(seconds=0.1, autonomous=True, enabled=True)
        assert robot.autonomousCommand is command
        control.step_timing(seconds=4.0, autonomous=True, enabled=True)

        assert not command.isScheduled()
        pose = drivetrain.get_state().pose
        assert pose.X() == pytest.approx(PRACTICE_GOAL.X(), abs=0.25)
        assert pose.Y() == pytest.approx(PRACTICE_GOAL.Y(), abs=0.25)

        control.step_timing(seconds=0.2, autonomous=True, enabled=False)
        control.step_timing(seconds=0.4, autonomous=True, enabled=True)
        assert command.isScheduled()
        control.step_timing(seconds=0.2, autonomous=True, enabled=False)
        assert not command.isScheduled()


def test_practice_auto_is_rejected_on_real_robot(monkeypatch):
    from commands import autonomous

    class RealRobot:
        @staticmethod
        def isSimulation():
            return False

    monkeypatch.setattr(autonomous, "RobotBase", RealRobot)
    with pytest.raises(RuntimeError, match="simulation-only"):
        autonomous.simulation_practice_auto(None)
