"""Read a local 2:3 frame. Only aggregate region measurements are printed."""
import argparse
import json
import statistics
from pathlib import Path

from PIL import Image, ImageOps


def measure(path):
    data = json.loads(Path(__file__).with_name("frames.json").read_text(encoding="utf-8"))
    with Image.open(path) as src:
        im = ImageOps.exif_transpose(src).convert("RGB")
    w, h = im.size
    if 3 * w != 2 * h:
        raise ValueError("Expected a full 2:3 portrait, no cropping or padding")
    result = {}
    for name, box in data["areas"].items():
        crop = im.crop(tuple(round(t * w / 420) for t in box))
        if not all(crop.size):
            raise ValueError(f"Empty region: {name}")
        pixels = list(crop.get_flattened_data() if hasattr(crop, "get_flattened_data")
                      else crop.getdata())
        y = [0.2126*r + 0.7152*g + 0.0722*b for r, g, b in pixels]
        foliage = [(r, g, b) for r, g, b in pixels if g >= 1.07*r and g >= 1.13*b and g > 28]
        mean = statistics.mean(y)
        result[name] = dict(
            bright=round(100 * sum(min(p) >= 192 for p in pixels) / len(y), 3),
            green=round(100 * len(foliage) / len(y), 3),
            shadow=round(100 * sum(v < 33 for v in y) / len(y), 3),
            luma=round(statistics.median(y), 1),
            spread=round(statistics.pstdev(y) / mean, 3) if mean else None,
            median=[statistics.median(p[c] for p in pixels) for c in range(3)],
            fol=[statistics.median(p[c] for p in foliage) for c in range(3)] if foliage else None,
        )
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image", type=Path)
    frames = json.loads(Path(__file__).with_name("frames.json").read_text(encoding="utf-8"))
    parser.add_argument("--check", choices=list(frames["values"]))
    args = parser.parse_args()
    result = measure(args.image)
    if args.check:
        reference = frames["values"][args.check]
        changed = [f"{box}.{key}" for box, values in reference.items()
                   for key, value in values.items() if result[box].get(key) != value]
        if changed:
            raise SystemExit(f"{args.check} differs in " + ", ".join(changed))
        print(args.check, "matches", len(result), "regions")
    else:
        print(json.dumps(result, indent=2))
