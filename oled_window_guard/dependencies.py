"""Read-only diagnostics for the supported KWin and Qt versions."""
from __future__ import annotations

import shutil
import subprocess
from typing import Callable, Sequence

from PySide6.QtCore import qVersion

from .build_target import QT_TARGET

TESTED_VERSIONS = {"kwin": "6.8.4", "plasma-workspace": "6.8.4",
                   "python3-pyside6": QT_TARGET}
REQUIRED_COMMANDS = ("kpackagetool6", "kreadconfig6", "rpm")


def _run(argv: Sequence[str]) -> str:
    return subprocess.run(argv, capture_output=True, text=True, timeout=2,
                          check=True).stdout.strip()


def check_dependencies(*, runner: Callable[[Sequence[str]], str] = _run,
                       which: Callable[[str], str | None] = shutil.which,
                       qt_version: str | None = None) -> dict:
    issues = []
    versions = {}
    for command in REQUIRED_COMMANDS:
        if which(command) is None:
            issues.append(f"missing command: {command}")
    for package, expected in TESTED_VERSIONS.items():
        try:
            observed = runner(["rpm", "-q", "--qf", "%{VERSION}", package])
        except (OSError, subprocess.SubprocessError):
            observed = None
        versions[package] = observed
        if observed != expected:
            issues.append(f"{package} {observed or 'unavailable'}; tested {expected}")
    observed_qt = qt_version if qt_version is not None else qVersion()
    versions["Qt"] = observed_qt
    if observed_qt != QT_TARGET:
        issues.append(f"Qt {observed_qt}; tested {QT_TARGET}")
    return {"supportedMatrix": not issues, "versions": versions, "issues": issues}
