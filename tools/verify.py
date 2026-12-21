"""Compare a completed build's Blender report to the original campus reference."""

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def compare(report, baseline):
    observed = {key: report[key] for key in ("objects", "types", "layout_digest")}
    changes = [key for key in observed if baseline[key] != observed[key]]
    changes.extend(key for key in ("unpacked", "unpacked_fonts", "libraries") if report[key])
    return changes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", nargs="?", type=Path, default=ROOT / "build/verification.json")
    args = parser.parse_args()
    report = json.loads(args.report.read_text("utf8"))
    baseline = json.loads((ROOT / "assembly/baseline.json").read_text("utf8"))
    changes = compare(report, baseline)
    if changes:
        raise SystemExit("Different from reference: " + ", ".join(changes))
    print(f"Reference matches: {report['objects']} objects in the campus model.")
    print("No unpacked images, fonts or external Blender libraries.")


if __name__ == "__main__":
    main()
