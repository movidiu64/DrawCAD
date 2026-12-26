"""The text of a GitHub release: the section of a version in CHANGELOG.md, the note about the Windows
installer and the link to the changes since the previous version.

Run: python tools/release_notes.py 1.5.1 [notes.md]   (to a file: a Windows shell would garble → and Ø; exit code 1 when CHANGELOG.md has no text for that version)
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPO = "https://github.com/movidiu64/DrawCAD"
WINDOWS = """### Windows
`DrawCAD-{v}-setup.exe` is the installer for Windows 10/11 (64-bit), the ZIP is the portable version. The installer is not code-signed, so SmartScreen may warn on first run: choose **More info → Run anyway**."""


def notes(text, version):
    """The release text for `version` from the changelog `text`, or None without a section for it."""
    parts = re.split(r"^## (\S+)[^\n]*\n", text, flags=re.M)  # [before, version, body, version, body, …]
    sections = list(zip(parts[1::2], parts[2::2]))
    for i, (v, body) in enumerate(sections):
        if v == version and body.strip():
            out = [body.strip(), WINDOWS.replace("{v}", version)]
            if i + 1 < len(sections):
                out.append(f"**Full changelog:** {REPO}/compare/v{sections[i + 1][0]}...v{version}")
            return "\n\n".join(out) + "\n"
    return None


if __name__ == "__main__":
    out = notes((ROOT / "CHANGELOG.md").read_text("utf-8"), sys.argv[1])
    if out is None:
        sys.exit(f"CHANGELOG.md has no text for {sys.argv[1]}")
    if len(sys.argv) > 2:
        Path(sys.argv[2]).write_text(out, "utf-8")
    else:
        sys.stdout.reconfigure(encoding="utf-8")
        print(out, end="")
