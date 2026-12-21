"""Update reviewed input hashes for one area, or for shared resources."""

import argparse
import json

from layout import AREAS, ROOT, digest, layout, read_json


def write(path, data):
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf8", newline="\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    choice = parser.add_mutually_exclusive_group(required=True)
    choice.add_argument("--area", choices=sorted(AREAS))
    choice.add_argument("--shared", action="store_true")
    choice.add_argument("--all", action="store_true")
    args = parser.parse_args()
    index = layout(args.area)
    files = sorted(
        {p for p in index.values() if p.suffix != ".py"}, key=lambda p: p.relative_to(ROOT).as_posix()
    )
    if args.shared or args.all:
        hashes = {
            p.relative_to(ROOT).as_posix(): digest(p)
            for p in files
            if not p.is_relative_to(ROOT / "areas")
        }
        write(ROOT / "assembly/inputs.json", hashes)
        print("shared", len(hashes))
    for area in sorted(AREAS):
        if args.all or area == args.area:
            folder = ROOT / "areas" / area
            path = folder / "area.json"
            spec = read_json(path)
            spec["inputs"] = {
                p.relative_to(folder).as_posix(): digest(p) for p in files if p.is_relative_to(folder)
            }
            write(path, spec)
            print(area, len(spec["inputs"]))


if __name__ == "__main__":
    main()
