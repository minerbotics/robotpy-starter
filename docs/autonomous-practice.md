# Autonomous practice (desktop only)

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

## Next: season paths and obstacle-aware navigation

The practice route follows a known free-space line; it does not perform
obstacle avoidance. Pathfinding stays disabled until kickoff and validation of
the season navgrid, starting poses, obstacle clearance, and robot dimensions.
PathPlanner may silently use an empty fallback grid if the file is missing.
Do not mistake a successful desktop run for evidence of collision safety.
