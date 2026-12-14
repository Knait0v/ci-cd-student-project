"""Insert the badge URL for the actual GitHub repository owner."""

from pathlib import Path
import re
import sys

if len(sys.argv) != 2 or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9-]{0,38}", sys.argv[1]):
    raise SystemExit("Usage: python configure_badge.py YOUR_GITHUB_USERNAME")

owner = sys.argv[1]
url = "https://github.com/" + owner + "/ci-cd-student-project/actions/workflows/ci.yml"
badge = "[![CI Status](" + url + "/badge.svg)](" + url + ")"
readme = Path(__file__).with_name("README.md")
text = readme.read_text(encoding="utf-8")
marker = "<!-- CI_BADGE -->"
text = text.replace(marker, marker + "\n" + badge, 1)
readme.write_text(text, encoding="utf-8")
print("Badge URL added. Its real status appears after a GitHub Actions run.")
