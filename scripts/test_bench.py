"""Exercise LinkoArts benchmark re-summarization with synthetic logs."""
import datetime as dt
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

POWERSHELL = os.environ.get("POWERSHELL") or shutil.which("pwsh") or shutil.which("powershell")
SCRIPT = Path(__file__).resolve().with_name("bench.ps1")


def quote_ps(path):
    return "'" + str(path).replace("'", "''") + "'"


def fixture(root, label, seconds, draws=800):
    path = root / label
    path.mkdir()
    (path / "summary.json").write_text(json.dumps({"label": label, "exit": 0}))
    start = dt.datetime(2026, 12, 2, tzinfo=dt.timezone.utc)
    lines = [
        f"{(start + dt.timedelta(seconds=t)).strftime('%Y-%m-%dT%H:%M:%SZ')} "
        f" INFO victory_gpu::host: 25.0 fps, 40.0 ms/frame "
        f"(5.0 preparing: copies 1.0 ms 1.0 MB, textures 2.0 ms 1.0 MB; "
        f"30.0 on the GPU; 0.0 copying back 0.0 MB), {draws} draws/frame, "
        f"dropped 0 without a host pipeline (0 being made)"
        for t in seconds
    ]
    (path / "victory.log").write_text("\n".join(lines) + "\n")
    return path


def run(*args):
    return subprocess.run(
        [POWERSHELL, "-NoLogo", "-NoProfile", "-File", SCRIPT, *args],
        text=True, capture_output=True, check=False
    )


def summary(path):
    return json.loads((path / "summary.json").read_text(encoding="utf-8-sig"))


@unittest.skipUnless(POWERSHELL, "PowerShell is required")
class BenchmarkSummaryTest(unittest.TestCase):
    def test_complete_and_partial_windows_are_distinguished(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            complete = fixture(root, "complete-sample", range(0, 66, 5))
            partial = fixture(root, "partial-sample", range(0, 21, 5))
            menu_only = fixture(root, "menu-sample", range(0, 66, 5), draws=200)
            for directory, expected in (
                (complete, True), (partial, False), (menu_only, False)
            ):
                with self.subTest(directory=directory.name):
                    result = run("-From", directory, "-Warmup", "0", "-Seconds", "60")
                    self.assertEqual(result.returncode, 0 if expected else 1, result.stdout + result.stderr)
                    self.assertIs(summary(directory)["complete"], expected)
            self.assertEqual(summary(complete)["median"]["fps"], 25.0)
            self.assertEqual(summary(partial)["lines"], 5)
            self.assertEqual(summary(menu_only)["lines"], 0)


    def test_comparison_shows_incomplete_and_legacy_status(self):
        with tempfile.TemporaryDirectory() as temp:
            directories = []
            for label, status in (("good", True), ("short", False), ("legacy", None)):
                path = Path(temp) / label
                path.mkdir()
                data = {"label": label, "lines": 20, "median": {"fps": 30}, "bands": []}
                if status is not None:
                    data["complete"] = status
                (path / "summary.json").write_text(json.dumps(data))
                directories.append(quote_ps(path))
            command = f"& {quote_ps(SCRIPT)} -Compare @({','.join(directories)})"
            result = subprocess.run(
                [POWERSHELL, "-NoLogo", "-NoProfile", "-Command", command],
                text=True, capture_output=True, check=False
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            for row in ("| good | complete |", "| short | incomplete |", "| legacy | unknown |"):
                self.assertEqual(result.stdout.count(row), 2, result.stdout)


if __name__ == "__main__":
    unittest.main()
