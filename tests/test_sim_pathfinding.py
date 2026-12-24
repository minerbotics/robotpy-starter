"""Simulation-only navigation regression tests."""
import time

import pytest
from ntcore import NetworkTableInstance
from wpilib.simulation import SendableChooserSim

from commands import sim_pathfinding as practice


def test_navigation_is_not_available_on_real_hardware(monkeypatch):
    class RealRobot:
        @staticmethod
        def isSimulation():
            return False

    monkeypatch.setattr(practice, "RobotBase", RealRobot)
    assert not practice.available()
    with pytest.raises(RuntimeError, match="requires simulation"):
        practice.practice_navigation(None, next(iter(practice.GOALS.values())))


def test_navigation_is_not_available_with_season_grid(monkeypatch, tmp_path):
    grid = tmp_path / "pathplanner" / "navgrid.json"
    grid.parent.mkdir()
    grid.write_text("{}")
    monkeypatch.setattr(practice, "getDeployDirectory", lambda: str(tmp_path))
    assert not practice.available()


@pytest.mark.parametrize("option", list(practice.GOALS))
def test_navigation(control, robot, option):
    with control.run_robot():
        control.step_timing(seconds=0.5, autonomous=True, enabled=False)
        chooser = SendableChooserSim("/SmartDashboard/Auto Mode:/")
        chooser.setSelected(option)
        assert NetworkTableInstance.getDefault().waitForListenerQueue(1.0)
        control.step_timing(seconds=0.2, autonomous=True, enabled=False)
        command = robot.container.getAutonomousCommand()
        drivetrain = robot.container.drivetrain
        assert drivetrain in command.getRequirements()
        control.step_timing(seconds=0.1, autonomous=True, enabled=True)
        assert robot.autonomousCommand is command
        assert command.isScheduled()

        poses = []
        for _ in range(125):
            # LocalADStar computes on a real-time background thread. Yield
            # between virtual-time steps instead of racing through the test.
            time.sleep(0.015)
            control.step_timing(seconds=0.1, autonomous=True, enabled=True)
            poses.append(drivetrain.get_state().pose)
            if not command.isScheduled():
                break

        assert not command.isScheduled()
        goal = practice.GOALS[option]
        # Navigation gets us into the neighborhood; precision alignment is a
        # separate stage. PathPlanner itself skips pathfinding within 0.5 m.
        assert poses[-1].translation().distance(goal.translation()) == pytest.approx(0, abs=0.5)
        assert any(abs(p.Y() - practice.START.Y()) > 1.0 for p in poses)
        # The robot center must stay outside the synthetic obstacle itself.
        assert all(
            not (practice.OBSTACLE_MIN.X() <= p.X() <= practice.OBSTACLE_MAX.X()
                 and practice.OBSTACLE_MIN.Y() <= p.Y() <= practice.OBSTACLE_MAX.Y())
            for p in poses
        )

        # Restart, then disable mid-run. The routine must release its requirement.
        control.step_timing(seconds=0.2, autonomous=True, enabled=False)
        control.step_timing(seconds=0.4, autonomous=True, enabled=True)
        assert command.isScheduled()
        control.step_timing(seconds=0.2, autonomous=True, enabled=False)
        assert not command.isScheduled()
