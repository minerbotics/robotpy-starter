# Autonomous practice (desktop only)

New to autonomous? Start with [Lesson 6](learning/06-autonomous.md) for the
concepts, then use this guide for the detailed simulation procedure.

We already use CTRE's AutoBuilder integration; the starter does not implement
another path follower. The 2026 robot configuration remains in
`deploy/pathplanner/settings.json`. It is not a validated 2027 configuration.

## First run

1. Launch **Robot: Simulate** in VS Code. Leave Robot State disabled.
2. In the simulator's **NetworkTables** menu, open **Pose** and the
   **SmartDashboard → Auto Mode:** chooser.
3. Select **SIM ONLY - Drive one meter**.
4. Switch Robot State to Autonomous. You do not need a joystick.
5. The practice routine resets odometry to (2 m, 2 m, 0°), then follows a
   straight path to (3 m, 2 m, 0°). Watch the Pose display.
6. Disable the simulator. Repeat with **Do nothing** selected; it must not
   start the practice path. Try disabling during the practice run, too.

The routine uses a fixed blue-origin coordinate frame and is not alliance
flipped. Coordinates are chosen for practice, not as season-specific targets.
Max requested translational speed and acceleration are 0.8 m/s and 0.8 m/s²;
the path has a zero end speed and a five-second timeout. The drivetrain
requirement prevents a manual command from owning it at the same time.
The command releases the drivetrain to Idle when finished or interrupted.
Do nothing remains the default. The practice routine is not registered on
real hardware, and its factory rejects non-simulation use.

## AdvantageScope live visualization

Install AdvantageScope if not already available with WPILib. With the desktop
simulation running, open AdvantageScope and choose **File → Connect to Simulator**
(the exact menu wording may vary by version). Use an evergreen field for this
practice; the new competition layout is not yet known. Add a **2D Field** tab
and drag these entries from the live NetworkTables tree into its Poses list:

| Topic | Display type |
| --- | --- |
| `/DriveState/Pose` | Robot |
| `/Auto/ActivePath` | Trajectory |
| `/Auto/TargetPose` | Ghost |

In AdvantageScope, the topics may be prefixed with `NT:`. ActivePath is a
Pose2d array and represents the planned geometric path, not a time-indexed
trajectory. It disappears when PathPlanner clears the active path. TargetPose
is the last controller setpoint and may remain after an auto ends.

Add a **Swerve** tab if desired; use the existing `/DriveState/ModuleStates`
and `/DriveState/ModuleTargets` struct arrays, in generated order FL, FR, BL,
BR, and check the dimensions against the robot settings.

See the [AdvantageScope field tutorial](https://docs.advantagescope.org/tutorials/to-the-field/)
and [PathPlanner on-the-fly paths documentation](https://pathplanner.dev/pplib-create-a-path-on-the-fly.html).

## Student exercise

Read `commands/autonomous.py`. Describe the difference between a waypoint's
travel heading and the robot's final rotation. Change the practice goal by a
small amount in simulation, predict the result, and update the test expectation.
Run `scripts/dev.py check` before submitting a PR. Never test these practice
coordinates on a physical robot.

## Pathfinding practice (desktop only)

The one-meter route follows a predetermined line. The two navigation exercises
instead ask PathPlanner's LocalADStar planner to compute a route at runtime.

1. Leave the simulator disabled and select **SIM ONLY - Navigate east** or
   **SIM ONLY - Navigate northeast**.
2. In AdvantageScope, keep Robot, ActivePath (Trajectory), and TargetPose (Ghost).
   Add these additional topics to the 2D Field tab:

   | Topic | Display type |
   | --- | --- |
   | `/Practice/Obstacle` | Trajectory |
   | `/Practice/Clearance` | Trajectory |
   | `/Practice/Goals` | Ghost |

   Use distinct colors for the obstacle outline and its clearance outline.
3. Enable Autonomous. The robot resets to (2.0, 3.5), then plans around the
   synthetic rectangle (3.5, 3.0) to (4.0, 4.0) and its 0.8 m practice padding.
   The goal positions are (5.8, 3.5) and (5.8, 5.5), in meters.
4. Watch how the active path goes around the obstacle. Verify the robot
   reaches the neighborhood of its destination, then disable and repeat.
5. Interrupt a run by disabling. It should cancel and return to Idle.

Navigation requests a maximum 1 m/s speed and 1 m/s² acceleration, zero goal
end velocity, and has a twelve-second timeout. The automated desktop test
checks an arrival tolerance of 0.5 m; this is **navigation**, not precision
scoring alignment. PathPlanner finishes a trajectory according to its planned
time, so the practice routine holds zero requested chassis speeds briefly, checks the
measured distance to the goal, and replans once if it is still outside 0.5 m.
The entire sequence, including the retry, shares the same twelve-second
timeout and uses the same padded obstacle. The SmartDashboard
`Practice Navigation Result` value reports Running, Arrived, Not arrived,
or Cancelled. A timeout or a finished command alone does not indicate
successful arrival.

The obstacle is a synthetic planning constraint and visual overlay, **not a
physics collision body**. The planner uses the library's otherwise empty
desktop grid intentionally, and receives the padded obstacle via its dynamic
obstacle API. No fake season navgrid is installed. These two options are
unavailable on real hardware and when a season navgrid exists; restart the
simulator after changing grid assets. The synthetic padding is not a verified
robot safety clearance. The test samples the simulated center of the robot;
it cannot certify real-world collision avoidance.

Student exercise: explain why the path is not straight, why the padded
rectangle is larger than the obstacle, and why reaching the destination's
neighborhood is different from final alignment.

## Next: season navigation

Competition pathfinding stays disabled until the new season navgrid, robot
footprint, starting poses, obstacle clearance, and target coordinates have been
verified. PathPlanner may silently use an empty fallback grid if the file is
missing; that is not safe competition data. See the
[PathPlanner navgrid editor](https://pathplanner.dev/gui-navigation-grid-editor.html).
Do not mistake a successful desktop run for evidence of collision safety.
