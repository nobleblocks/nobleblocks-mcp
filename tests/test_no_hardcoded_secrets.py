"""Fails if a token or password literal is written into a tracked file. Credentials come from the environment.
Run: pytest tests/test_no_hardcoded_secrets.py  (or python3 tests/test_no_hardcoded_secrets.py)"""
import pathlib
import re
import subprocess

ROOT = pathlib.Path(__file__).resolve().parents[1]
MARKER = "*" * 3 + "REMOVED" + "*" * 3  # left behind by a history scrub; must never stay in code
LITERAL = re.compile(r"""(?i)(?:token|pass(?:word)?|secret)\w*["']?\s*[:=]\s*["']?([A-Za-z0-9_\-+=.]{12,})(?:["'\s]|$)""")


def offending_lines():
    files = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split()
    for f in files:
        p = ROOT / f
        if not p.is_file() or p.suffix not in {".py", ".md", ".json", ".toml", ".yml", ".yaml", ".sh", ".txt", ""}:
            continue
        for i, line in enumerate(p.read_text(errors="ignore").splitlines(), 1):
            if MARKER in line or LITERAL.search(line):
                yield f"{f}:{i}"


def test_no_hardcoded_secrets():
    bad = list(offending_lines())
    assert not bad, f"hardcoded credential or scrub marker at: {bad}"


if __name__ == "__main__":
    test_no_hardcoded_secrets()
    print("ok")
