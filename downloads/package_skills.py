"""Build the Claude web download for people with an existing Stax connection."""

import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

here = Path(__file__).resolve().parent
plugin = here.parent / "plugins" / "stax-labs"
manifest = ".claude-plugin/plugin.json"
metadata = json.loads((plugin / manifest).read_text(encoding="utf-8"))
metadata.update(
    name="stax-labs-skills",
    displayName="Stax Labs Skills",
    description="Five research workflows for your existing Stax Labs connector. Screen US stocks, cite filings and compare historical returns with the S&P 500.",
)
skills = sorted(plugin.glob("skills/*/SKILL.md"))
if len(skills) != 5:
    raise ValueError("Expected five Stax Labs skills")

# Leave .mcp.json out so the upload never registers a second server.
with ZipFile(here / "stax-labs-skills.zip", "w") as archive:
    archive.writestr(ZipInfo(manifest), json.dumps(metadata, indent=2) + "\n")
    for path in [plugin / "LICENSE", plugin / ".claude-plugin/icon.png", *skills]:
        entry = ZipInfo(path.relative_to(plugin).as_posix())
        archive.writestr(entry, path.read_bytes(), compress_type=ZIP_DEFLATED)
