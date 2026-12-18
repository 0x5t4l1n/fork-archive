import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main():
    data = json.loads((ROOT / "forks-backup.json").read_text(encoding="utf-8"))
    data = sorted(data, key=lambda r: r.get("updatedAt", ""), reverse=True)
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    lines = [
        "# Fork Archive",
        "",
        "Backup list of forked repositories (generated from `forks-backup.json`).",
        "",
        f"- **Total forks:** {len(data)}",
        f"- **Last updated:** {now}",
        "",
        "| # | Repository | Last Updated | Archived |",
        "|---|------------|--------------|----------|",
    ]
    for i, r in enumerate(data, 1):
        name = str(r.get("name", "")).replace("|", "\\|")
        upd = str(r.get("updatedAt", "")).replace("T", " ").rstrip("Z")
        arch = "Yes" if r.get("isArchived") else "No"
        lines.append(f"| {i} | [{name}]({r.get('url', '')}) | {upd} | {arch} |")
    (ROOT / "README.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
