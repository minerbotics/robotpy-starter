# Vision and autonomous roadmap

The [desktop autonomous practice routine](autonomous-practice.md) and live path
telemetry are implemented, along with a simulation-only synthetic obstacle
exercise. The remaining roadmap is planned work; vision and competition
obstacle-aware navigation are not enabled yet.

1. Validate 2027 drivetrain/odometry migration and desktop simulation.
2. Confirm Limelight model/firmware; measure the mounting transform and field layout.
3. Add a real Limelight NetworkTables input and deterministic fake vision source
   using a shared pose/timestamp/quality contract.
4. Reject malformed, stale, duplicate, implausible or low-confidence observations.
   Use a fixed blue-origin field frame. For MegaTag2, verify robot orientation and
   account for correlation with the gyro. Convert capture timestamp exactly once
   (the existing CTRE wrapper converts FPGA timestamps).
5. Log accepted/rejected poses and odometry in AdvantageScope; validate loss of
   tags and camera disconnection.
6. Test reliable preplanned autos, named sensor-based actions with timeouts,
   then pathfinding to a target and precise final alignment.
7. Require safe cancellation, driver control recovery, bounded motion, and
   supervised tests. Pathfinding only knows mapped obstacles, not moving robots.
8. After kickoff update game assets and verified targets.

Treat unconfirmed offsets, gains and field coordinates as unknown, never defaults.
