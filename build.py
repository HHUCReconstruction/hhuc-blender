"""Build the HHUC campus from source with Python 3.11+ and Blender 5.3."""

import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

from tools.layout import ROOT, STEPS, NAMES, AREAS, check, materialize, read_json


def first_existing(paths, label):
    for p in paths:
        if p and Path(p).is_file():
            return str(Path(p).resolve())
    raise SystemExit(f"Missing {label}. See README.md for setup.")


def setup_env():
    fonts = Path(os.environ.get("WINDIR", "C:/Windows")) / "Fonts"
    env = dict(
        os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1", PYTHONHASHSEED="0", PYTHONUNBUFFERED="1"
    )
    for lang, name in [("ZH", "simhei.ttf"), ("EN", "timesbd.ttf")]:
        key = f"HHUC_FONT_{lang}"
        env[key] = first_existing([os.getenv(key), fonts / name], key)
    return env


def execute(binary, stage, mode, env, threads, logs):
    log = logs / f"{stage.name}-{mode}.log"
    args = [
        binary,
        "--factory-startup",
        "-b",
        "-t",
        str(threads),
        "--python-exit-code",
        "80",
        "--python",
        str(ROOT / "tools/compile_scene.py"),
        "--",
        mode,
    ]
    t = str(stage / "temp")
    i = NAMES.index(stage.name)
    env = dict(
        env,
        TEMP=t,
        TMP=t,
        TMPDIR=t,
        HHUC_STAGE=str(stage),
        HHUC_PREVIOUS=NAMES[i - 1] if i else "",
        HHUC_ENGLISH_NAMES=str(int(i >= NAMES.index("amenities"))),
    )
    stats = stage / "proof" / f"{mode}-stats.json"
    stats.unlink(missing_ok=True)
    with log.open("wb") as fp:
        process = subprocess.run(args, cwd=stage, env=env, stdout=fp, stderr=subprocess.STDOUT)
    if process.returncode or not stats.is_file():
        print(log.read_text("utf8", errors="replace")[-2200:], file=sys.stderr)
        raise SystemExit(f"Blender failed. See {log}")
    return json.loads(stats.read_text("utf8"))


def validate_pass(spec, summary, previous_count):
    delta = summary["objects"] - previous_count
    for key, actual in (("object_delta", delta),):
        if actual != spec[key]:
            raise SystemExit(f"{spec['name']}: expected {spec[key]} {key}, got {actual}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--blender", default=os.getenv("BLENDER_BIN"))
    parser.add_argument("--threads", type=int, default=8)
    parser.add_argument("--output", type=Path, default=ROOT / "build")
    parser.add_argument("--check", action="store_true", help="Only validate sources and assets")
    parser.add_argument("--list-areas", action="store_true", help="Show area names and source folders")
    parser.add_argument("--area", help="Check one area's sources plus shared modules; requires --check")
    parser.add_argument(
        "--resume", action="store_true", help="Resume a failed pass in the same build tree"
    )
    parser.add_argument("--replace", action="store_true", help="Allow replacing an existing final file")
    opts = parser.parse_args()
    if opts.list_areas:
        for name in sorted(AREAS):
            title = read_json(f"areas/{name}/area.json")["title"]
            print(f"{name:18} {title}   areas/{name}/")
        return
    if opts.area and not opts.check:
        parser.error("--area is used with --check")
    if not 1 <= opts.threads <= 1024:
        parser.error("threads must be from 1 to 1024")
    if sys.version_info < (3, 11):
        parser.error("Python 3.11 or later required")
    index = check(opts.area)
    print("Source & inputs OK:", opts.area or "all areas", flush=True)
    if opts.check:
        return
    exe = first_existing(
        [
            opts.blender,
            shutil.which("blender"),
            "D:/Blender/blender.exe",
            "C:/Program Files/Blender Foundation/Blender 5.3/blender.exe",
            "/Applications/Blender.app/Contents/MacOS/Blender",
        ],
        "Blender 5.3",
    )
    env = setup_env()
    out = opts.output.resolve()
    out.mkdir(exist_ok=True, parents=True)
    target = out / "HHUC.blend"
    if target.exists() and not opts.replace:
        parser.error(f"{target} exists. Choose a new --output, or use --replace.")
    logs = out / "logs"
    logs.mkdir(exist_ok=True)
    resume = out / ".progress.json"
    cursor = 0
    if opts.resume:
        if not resume.is_file():
            parser.error("No interrupted build in this output directory.")
        state = json.loads(resume.read_text("utf8"))
        work = (out / state["folder"]).resolve()
        if work.parent != out or not work.name.startswith(".hhuc-") or not work.is_dir():
            raise SystemExit("Unrecognized resume workspace")
        cursor = NAMES.index(state["stage"])
        if cursor and not (work / NAMES[cursor - 1] / "checkpoint.blend").is_file():
            parser.error("Previous checkpoint missing. Start a clean build in another directory.")
    else:
        if resume.exists():
            parser.error("Interrupted build found. Use --resume or a new --output.")
        work = Path(tempfile.mkdtemp(prefix=".hhuc-", dir=out))
    materialize(work, index)

    def mark(name):
        temp = work / "progress.tmp"
        temp.write_text(json.dumps(dict(folder=work.name, stage=name)), "utf8")
        temp.replace(resume)

    previous_count = sum(s["object_delta"] for s in STEPS[:cursor])
    # Each pass reads just one previous .blend. Its predecessor is then discarded.
    for n, spec in enumerate(STEPS):
        if n < cursor:
            continue
        mark(spec["name"])
        stage = work / spec["name"]
        final = n == len(STEPS) - 1
        print(f"[{n + 1:02}/{len(STEPS)}] {spec['name']}  {spec['title']}", flush=True)
        start = time.monotonic()
        summary = execute(exe, stage, "make" if final else "save", env, opts.threads, logs)
        if not (stage / ("HHUC.blend" if final else "checkpoint.blend")).is_file():
            raise SystemExit(f"No output for {spec['name']}")
        validate_pass(spec, summary, previous_count)
        previous_count = summary["objects"]
        shutil.copyfile(
            stage / "proof" / ("make-stats.json" if final else "save-stats.json"),
            logs / f"{stage.name}.json",
        )
        print(
            "  ",
            summary["objects"],
            "objects,",
            round(time.monotonic() - start, 1),
            "s",
            flush=True,
        )
        if not final:
            mark(NAMES[n + 1])
            if n:
                (work / NAMES[n - 1] / "checkpoint.blend").unlink(missing_ok=True)
    result = execute(exe, work / "boundary", "check", env, opts.threads, logs)
    shutil.copyfile(work / "boundary/proof/changes.json", logs / "boundary.json")
    (out / "verification.json").write_text(json.dumps(result, indent=2, ensure_ascii=False), "utf8")
    (work / "boundary/HHUC.blend").replace(target)
    resume.unlink()
    if work.parent == out and work.name.startswith(".hhuc-"):
        shutil.rmtree(work)
    print("Verified:", target, flush=True)


if __name__ == "__main__":
    main()
