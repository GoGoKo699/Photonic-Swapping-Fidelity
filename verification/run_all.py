"""Run the finite swapping checks from any working directory."""

import subprocess
import sys
from pathlib import Path

repository = Path(__file__).resolve().parents[1]
checks = (
    repository / "verification" / "check_two_photon.py",
    repository / "tools" / "verify_ancillary.py",
)
for check in checks:
    subprocess.run([sys.executable, str(check)], check=True, cwd=repository)
