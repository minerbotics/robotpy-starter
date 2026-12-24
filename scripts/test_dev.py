import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from dev import check, robot_requirements


class TestDevelopmentTools(unittest.TestCase):
    def parse(self, config):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "pyproject.toml"
            path.write_text(config, encoding="utf-8")
            return robot_requirements(path)

    def test_2026_config(self):
        self.assertEqual(
            self.parse('[tool.robotpy]\nrobotpy_version="2026.2.2"\ncomponents=["commands2"]\nrequires=["phoenix6~=26.1"]\n'),
            ["robotpy[commands2]==2026.2.2", "phoenix6~=26.1"],
        )

    def test_without_components(self):
        self.assertEqual(
            self.parse('[tool.robotpy]\nrobotpy_version="2027.0.0a8"\n'),
            ["robotpy==2027.0.0a8"],
        )

    def test_reject_range(self):
        with self.assertRaises(ValueError):
            self.parse('[tool.robotpy]\nrobotpy_version="~=2026.2"\n')

    @patch("dev.env_run")
    def test_check_never_deploys(self, runner):
        check()
        self.assertEqual(runner.call_count, 3)
        self.assertEqual(runner.call_args.args, ("-m", "robotpy", "test"))


if __name__ == "__main__":
    unittest.main()
