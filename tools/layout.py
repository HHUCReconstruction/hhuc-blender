"""Resolve per-area manifests. Only this module knows the on-disk source layout."""

import ast
import hashlib
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read_json(path):
    return json.loads((ROOT / path).read_text("utf8"))


STEPS = read_json("assembly/order.json")
NAMES = [step["name"] for step in STEPS]
AREAS = {area for step in STEPS for area in step["areas"]}


def modules(folder, names, dest):
    for name in names:
        if not name.isidentifier():
            raise ValueError(f"Invalid module name {name!r}")
        yield folder / (name + ".py"), dest / (name + ".py")


def inputs(folder, dest):
    base = folder / "inputs"
    for p in sorted(base.rglob("*")):
        if p.is_file() and not p.name.startswith(".") and p.suffix not in (".md", ".pyc"):
            if p.suffix == ".py":
                raise ValueError(f"Code belongs outside inputs: {p}")
            yield p, dest / p.relative_to(base)


def files(zone=None):
    for area in sorted(AREAS if zone is None else {zone}):
        folder = ROOT / "areas" / area
        config = read_json(folder / "area.json")
        stages = {s["name"] for s in STEPS if area in s["areas"]}
        if set(config["parts"]) != stages:
            raise ValueError(f"Inconsistent stage registrations for {area}")
        for stage, part in config["parts"].items():
            sub = part["folder"]
            if sub != "." and not sub.isidentifier():
                raise ValueError(f"Invalid source folder {sub}")
            yield from modules(folder / sub, part["modules"], Path(stage))
            yield from inputs(folder / sub, Path(stage))
        yield from modules(folder / "components", config.get("components", []), Path("core") / area)
    for rel, names in read_json("assembly/modules.json").items():
        folder = ROOT / rel
        if folder.parent not in (ROOT / "assembly", ROOT / "shared") or folder.name not in NAMES + [
            "core"
        ]:
            raise ValueError(f"Unknown system folder {rel}")
        yield from modules(folder, names, Path(folder.name))
    for name in NAMES:
        yield from inputs(ROOT / "shared" / name, Path(name))
    for p in sorted((ROOT / "assets").glob("*/*")):
        if p.is_file() and not p.name.startswith(".") and p.suffix != ".md":
            yield p, Path("assets", p.name)


def layout(zone=None):
    result = {}
    for src, dst in files(zone):
        if dst in result:
            raise ValueError(f"Duplicate role for {dst}: {src} and {result[dst]}")
        if not src.is_file() or not src.resolve().is_relative_to(ROOT):
            raise ValueError(f"Missing or external module: {src}")
        result[dst] = src
    known = set(result.values())
    for top in ("areas" if not zone else f"areas/{zone}", "shared", "assembly"):
        for script in (ROOT / top).rglob("*.py"):
            if script not in known:
                raise ValueError(f"Unregistered script: {script}")
    return result


def digest(p):
    with p.open("rb") as fp:
        return hashlib.file_digest(fp, "sha256").hexdigest()


def check_code(src, dest, index):
    tree = ast.parse(src.read_text("utf8"), str(src))
    compile(tree, str(src), "exec")
    for call in ast.walk(tree):
        if not isinstance(call, ast.Call) or not isinstance(call.func, ast.Name):
            continue
        if call.func.id in ("exec", "eval"):
            raise ValueError(f"Use registered components rather than dynamic code in {src}")
        if call.func.id == "run_part" and src.is_relative_to(ROOT / "areas"):
            name = ast.literal_eval(call.args[0])
            target = index.get(dest.with_name(name + ".py"))
            owner = Path(*src.relative_to(ROOT).parts[:2])
            if not target or not target.is_relative_to(ROOT / owner):
                raise ValueError(f"Unregistered or cross-area part {name!r} in {src}")
        if call.func.id != "component":
            continue
        name = ast.literal_eval(call.args[0])
        path = Path("core", name + ".py")
        if path not in index:
            raise ValueError(f"Unknown component {name!r} in {src}")
        if "/" in name:
            owner = name.split("/", 1)[0]
            if not src.is_relative_to(ROOT / "areas" / owner):
                raise ValueError(f"Private component {name!r} referenced from {src}")


def check(zone=None):
    if zone is not None and zone not in AREAS:
        raise ValueError(f"Unknown area {zone!r}. Choose from {', '.join(sorted(AREAS))}")
    index = layout(zone)
    expected = read_json("assembly/inputs.json")
    for area in sorted(AREAS if zone is None else {zone}):
        local = read_json(f"areas/{area}/area.json")
        for name, value in local["inputs"].items():
            expected[f"areas/{area}/{name}"] = value
    errors = []
    for dest, p in index.items():
        key = p.relative_to(ROOT).as_posix()
        if p.suffix == ".py":
            check_code(p, dest, index)
        elif expected.get(key) != digest(p):
            errors.append(f"Modified or unlisted input: {key}")
    known = {p.relative_to(ROOT).as_posix() for p in index.values()}
    for key in expected.keys() - known:
        errors.append(f"Missing input: {key}")
    for name in NAMES:
        if name == "boundary" and zone and zone != "boundary":
            continue
        if Path(name, "run.py" if name != "boundary" else "campus20.py") not in index:
            errors.append(f"Missing entry for {name}")
    if errors:
        raise ValueError("\n".join(errors))
    return index


def materialize(work, index):
    for name in NAMES:
        for folder in ("temp", "proof", "refs"):
            (work / name / folder).mkdir(parents=True, exist_ok=True)
    for rel, p in index.items():
        dest = work / rel
        dest.parent.mkdir(exist_ok=True, parents=True)
        shutil.copyfile(p, dest)
