"""Validate and export an AI video production plan."""
from __future__ import annotations
import argparse
import csv
import json
from pathlib import Path

def plan(data: dict) -> list[dict]:
    if not isinstance(data, dict):
        raise ValueError("Project must be a JSON object")
    for key in ("title", "visual_style", "continuity"):
        if not isinstance(data.get(key), str) or not data[key].strip():
            raise ValueError(f"Missing non-empty {key}")
    total = data.get("duration_seconds")
    shots = data.get("shots")
    if type(total) is not int or total <= 0 or not isinstance(shots, list) or not shots:
        raise ValueError("Supply a positive integer duration and at least one shot")
    rows, seen, elapsed = [], set(), 0
    for shot in shots:
        if not isinstance(shot, dict):
            raise ValueError("Each shot must be an object")
        sid, description, seconds = shot.get("id"), shot.get("description"), shot.get("seconds")
        if not isinstance(sid, str) or not sid.strip() or sid in seen:
            raise ValueError("Shot IDs must be unique non-empty strings")
        if not isinstance(description, str) or not description.strip() or type(seconds) is not int or seconds <= 0:
            raise ValueError(f"Invalid description or duration in {sid}")
        seen.add(sid)
        rows.append({"shot": sid, "start": elapsed, "end": elapsed + seconds, "seconds": seconds,
                     "description": description,
                     "prompt": f"{data['visual_style']}. Continuity: {data['continuity']}. Action: {description}"})
        elapsed += seconds
    if elapsed != total:
        raise ValueError(f"Shots total {elapsed}s; expected {total}s")
    return rows

def export(data: dict, folder: Path) -> list[dict]:
    rows = plan(data)
    folder.mkdir(parents=True, exist_ok=True)
    with (folder / "timeline.csv").open("w", newline="", encoding="utf-8") as out:
        writer = csv.DictWriter(out, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    lines = [f"# {data['title']}", f"Total duration: {data['duration_seconds']} seconds", ""]
    for row in rows:
        lines += [f"## {row['shot']} | {row['start']}–{row['end']}s", row["prompt"], ""]
    (folder / "storyboard.md").write_text("\n".join(lines), encoding="utf-8")
    return rows

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    parser.add_argument("--output", type=Path, default=Path("output"))
    args = parser.parse_args()
    try:
        rows = export(json.loads(args.project.read_text(encoding="utf-8")), args.output)
    except (OSError, ValueError) as exc:
        parser.exit(2, f"Error: {exc}\n")
    print(f"Exported {len(rows)} shots to {args.output}")

if __name__ == "__main__":
    main()
