#!/usr/bin/env python3
"""Run each UrlValidatorTest method individually and record method coverage spectra."""
from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
import urllib.request
from pathlib import Path
from typing import Iterable, List

PROJECT_ROOT = Path(__file__).resolve().parent
TEST_CLASS = "org.apache.commons.validator.routines.UrlValidatorTest"
TEST_SOURCE = PROJECT_ROOT / "src" / "test" / "java" / "org" / "apache" / "commons" / "validator" / "routines" / "UrlValidatorTest.java"
SPECTRA_DIR = PROJECT_ROOT / "target" / "spectra"
COVERAGE_LOG = PROJECT_ROOT / "target" / "method-coverage.log"

CONSOLE_VERSION = "1.11.3"
CONSOLE_ARTIFACT = f"junit-platform-console-standalone-{CONSOLE_VERSION}.jar"
CONSOLE_URL = (
    "https://repo.maven.apache.org/maven2/org/junit/platform/"
    f"junit-platform-console-standalone/{CONSOLE_VERSION}/{CONSOLE_ARTIFACT}"
)
TOOLS_DIR = PROJECT_ROOT / "target" / "tools"
DEFAULT_CONSOLE_JAR = TOOLS_DIR / CONSOLE_ARTIFACT

TEST_REGEX = re.compile(r"@Test\s*(?:\(.*?\)\s*)?(?:public\s+)?void\s+(\w+)\s*\(")


def discover_tests(source: Path) -> List[str]:
    """Parse the test source file and return the ordered list of @Test method names."""
    text = source.read_text(encoding="utf-8")
    tests: List[str] = []
    for match in TEST_REGEX.finditer(text):
        tests.append(match.group(1))
    return tests


def ensure_console_jar(console_jar: Path, url: str = CONSOLE_URL) -> Path:
    """Ensure the JUnit console launcher JAR exists locally and return its path."""
    console_jar.parent.mkdir(parents=True, exist_ok=True)
    if not console_jar.exists():
        print(f"Downloading {console_jar.name} ...")
        with urllib.request.urlopen(url) as response, console_jar.open("wb") as target:
            target.write(response.read())
    return console_jar


def run_test(java_cmd: str, console_jar: Path, test_class: str, method: str) -> int:
    """Run a single JUnit Jupiter test method using the console launcher."""
    classpath = os.pathsep.join(
        [str(PROJECT_ROOT / "target" / "test-classes"), str(PROJECT_ROOT / "target" / "classes")]
    )
    cmd = [
        java_cmd,
        "-jar",
        str(console_jar),
        "--class-path",
        classpath,
        "--select-method",
        f"{test_class}#{method}",
    ]
    process = subprocess.run(cmd, cwd=PROJECT_ROOT)
    return process.returncode


def write_spectrum(index: int, status: str) -> None:
    """Write the per-test spectrum file based on the coverage log and status."""
    SPECTRA_DIR.mkdir(parents=True, exist_ok=True)
    outfile = SPECTRA_DIR / f"T{index}.txt"
    lines: List[str] = []
    if COVERAGE_LOG.exists():
        lines = COVERAGE_LOG.read_text(encoding="utf-8").splitlines()
    outfile.write_text("\n".join(lines + [status]) + "\n", encoding="utf-8")


def main(argv: Iterable[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--java", default=os.environ.get("JAVA_CMD", "java"), help="Path to the java executable (default: java)")
    parser.add_argument(
        "--console-jar",
        default=str(DEFAULT_CONSOLE_JAR),
        help=f"Path to junit-platform-console-standalone JAR (default: {DEFAULT_CONSOLE_JAR})",
    )
    parser.add_argument("--test-class", default=TEST_CLASS, help="Fully-qualified test class to execute")
    parser.add_argument("--tests", nargs="*", help="Explicit list of test method names to run. Defaults to parsing the source file.")
    args = parser.parse_args(list(argv))

    if args.tests:
        test_methods = list(dict.fromkeys(args.tests))  # preserve order, remove duplicates
    else:
        if not TEST_SOURCE.exists():
            raise SystemExit(f"Cannot find test source file: {TEST_SOURCE}")
        test_methods = discover_tests(TEST_SOURCE)

    if not test_methods:
        print("No test methods found.")
        return 1

    console_jar = ensure_console_jar(Path(args.console_jar))

    for idx, method in enumerate(test_methods, start=1):
        print(f"=== Running T{idx}: {args.test_class}#{method} ===")
        if COVERAGE_LOG.exists():
            COVERAGE_LOG.unlink()
        exit_code = run_test(args.java, console_jar, args.test_class, method)
        status = "PASS" if exit_code == 0 else "FAIL"
        write_spectrum(idx, status)
        print(f"Saved target/spectra/T{idx}.txt [{status}]")

    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
