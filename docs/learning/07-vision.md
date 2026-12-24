# 7. Explore vision (optional until the team implements it)

[← Previous: 6](06-autonomous.md) | [Learning path](README.md) | [Next: 8 →](08-first-contribution.md)

Our team plans to use a Limelight. A camera can detect AprilTags—known markers on the field. With calibrated geometry and a known field layout, the robot can estimate position from its observations. The estimate is imperfect: distance, visibility, movement, camera delay and measurement quality affect its reliability.

Vision is not an automatic fix for bad odometry. A pose measurement must have known units, coordinate frame, timestamp and quality. Missing or stale readings should not be treated as fresh observations. Read the team's [vision-autonomous.md](../vision-autonomous.md) roadmap; no real Limelight fusion is implemented yet, and the camera model and mounting transform must be verified.

**Read:** [WPILib: What are AprilTags?](https://docs.wpilib.org/en/stable/docs/software/vision-processing/apriltag/apriltag-intro.html), [Limelight NetworkTables API](https://docs.limelightvision.io/docs/docs-limelight/apis/complete-networktables-api).

Practice in ordinary Python: write a function that returns False for an invalid simulated measurement, True for a valid fresh measurement, and test both cases. This is a toy validation exercise, not production vision processing.

**Checkpoint:** Explain what an AprilTag tells the robot, why old camera measurements can cause errors, and why we compare vision with odometry rather than blindly trusting every camera reading.

---

[← Previous: 6](06-autonomous.md) | [Learning path](README.md) | [Next: 8 →](08-first-contribution.md)
