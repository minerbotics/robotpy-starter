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
