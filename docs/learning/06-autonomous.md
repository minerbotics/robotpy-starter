# 6. Autonomous and pathfinding

[← Previous: 5](05-simulation.md) | [Learning path](README.md) | [Next: 7 →](07-vision.md)

Autonomous is composed of actions, just like teleop commands. A **pose** describes the robot's position (x, y in meters) and orientation. **Odometry** estimates the pose from motion sensors. A **path** describes the geometric route. A **trajectory** adds time and motion information. **Pathfinding** calculates a route to a goal using a map and obstacles; it does not automatically know about other moving robots.

## First autonomous exercise

1. Open [autonomous-practice.md](../autonomous-practice.md) for the full procedure and controls.

2. Launch simulation and open the SmartDashboard Auto Mode chooser in NetworkTables.

3. Select SIM ONLY - Drive one meter, then enable Autonomous. Observe the robot reset to (2, 2) and drive toward (3, 2).

4. Add `/Auto/ActivePath` as a Trajectory and `/Auto/TargetPose` as a Ghost in AdvantageScope. Compare requested vs actual motion.

5. Test Do nothing, then repeat and disable during a run. Check that both behave correctly.

6. Open `commands/autonomous.py`. Find the start pose, goal pose, speed constraints, timeout and command composition. Explain each one. With a mentor-approved practice issue and on your own branch, change one simulation-only practice coordinate, predict the result, update the corresponding test, and verify it.

## Pathfinding exercise

1. Select SIM ONLY - Navigate east or SIM ONLY - Navigate northeast when the starter's no-season-grid condition is satisfied.

2. Add `/Practice/Obstacle` and `/Practice/Clearance` as Trajectory overlays and `/Practice/Goals` as Ghosts in AdvantageScope.

3. Enable Autonomous. Compare the calculated route with the straight one-meter practice path.

4. Explain why the obstacle's clearance buffer is larger than the obstacle itself, and why navigation to the general vicinity of a target is not precise alignment.

5. Check SmartDashboard's `Practice Navigation Result` after a run: Arrived means the pose was within 0.5 m of the goal when the routine finished. Not arrived means it did not reach that tolerance. Disable during a run and check that the command cancels.

The obstacle is a planning constraint, not a physics collision body. All practice routines are simulator-only. Competition navigation is not enabled until a mentor verifies the real season navgrid, field geometry and hardware.

**Read:** [PathPlanner library documentation](https://pathplanner.dev/pathplannerlib.html), [on-the-fly paths](https://pathplanner.dev/pplib-create-a-path-on-the-fly.html), and [navgrid editor](https://pathplanner.dev/gui-navigation-grid-editor.html). [WPILib coordinate systems](https://docs.wpilib.org/en/stable/docs/software/advanced-controls/geometry/coordinate-systems.html).

**Checkpoint:** Demonstrate an autonomous path and a pathfinding route. Identify the difference between target and actual pose, explain command completion and interruption, and show the test suite passing after a small simulation-only change.

---

[← Previous: 5](05-simulation.md) | [Learning path](README.md) | [Next: 7 →](07-vision.md)
