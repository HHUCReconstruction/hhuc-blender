"""Read committed evidence and compare it to the last explicit review for each modeling area."""

from collections import defaultdict
from functools import lru_cache
import json
import subprocess
from .query import ROOT, load
from .places import indexed
from .media import key, Files

INDEX = "references/annotations.json"
MAP = "references/campus.json"
REVIEWS = "references/reviews"
UNASSIGNED = "_unassigned"


def git(*args):
    result = subprocess.run(["git", *args], cwd=ROOT, capture_output=True)
    if result.returncode:
        raise ValueError(result.stderr.decode("utf8", "replace").strip())
    return result.stdout.decode("utf8").strip()


def revision(ref):
    return git("rev-parse", "--verify", "--end-of-options", ref + "^{commit}")


def versioned(ref, path):
    return json.loads(git("show", f"{ref}:{path}"))


def snapshot(data):
    features = indexed(data["features"] + data.get("places", []))
    poses = indexed(data["poses"])
    # Include contextual roads in the affected building's queue as well.
    owners = defaultdict(set)
    for f in features.values():
        for related in f.get("related", []):
            owners[related].add(f["area"])
    records = {}
    for m in data["media"]:
        pose = poses.get(m["pose"], {})
        roles = {
            "subject": m["subject_refs"],
            "camera": [m["camera_ref"]] if m["camera_ref"] else [],
            "candidate": m.get("candidate_refs", []),
        }
        explicit = set().union(*roles.values())
        impacts = defaultdict(set)
        for role, refs in roles.items():
            for k in refs:
                f = features[k]
                impacts[f["area"]].add(role)
                for area in owners.get(k, set()):
                    impacts[area].add("context")
        if not explicit:
            impacts[UNASSIGNED].add("unassigned")
        # Keep computed suggestions separate from named evidence.
        for k in pose.get("inside", []):
            impacts[features[k]["area"]].add("inside")
        for group in ("axis_intersections", "local_intersections"):
            for item in pose.get(group, []):
                impacts[features[item["id"]]["area"]].add("axis")
        name = m["asset"]["path"]
        identity = m.get("asset_id", key(name))
        if identity in records:
            raise ValueError("重复素材 " + identity)
        records[identity] = dict(
            file=name,
            **roles,
            details=m.get("details", []),
            precision=m.get("precision"),
            basis=m.get("basis"),
            pose=[pose.get(k) for k in ("x", "y", "angle")] if pose else None,
            locations={
                k: [features[k]["name"], features[k]["area"]] for k in sorted(explicit)
            },
            impacts={area: sorted(r) for area, r in sorted(impacts.items())},
        )
    return records


@lru_cache(maxsize=5)
def at(ref):
    if not git("ls-tree", "--name-only", ref, "--", INDEX):
        return {}
    return snapshot(load(versioned(ref, MAP), versioned(ref, INDEX)))


def compare(old, new):
    # Earlier revisions predate asset IDs. Match those by basename only.
    names = {key(m["file"]): uid for uid, m in new.items()}
    previous = {
        names.get(uid, uid) if uid == key(m["file"]) else uid: m
        for uid, m in old.items()
    }
    for uid in sorted(previous.keys() | new.keys()):
        before, after = previous.get(uid), new.get(uid)
        if before == after:
            continue
        action = "added" if not before else "removed" if not after else "changed"
        fields = (
            [k for k in before if before[k] != after[k]] if before and after else []
        )
        yield dict(
            asset_id=uid,
            file=(after or before)["file"],
            action=action,
            fields=fields,
            before=before,
            after=after,
            areas=sorted(
                set((before or {}).get("impacts", {}))
                | set((after or {}).get("impacts", {}))
            ),
        )


def upstream():
    """Check freshness without pulling, switching branches or touching local files."""
    branch = git("branch", "--show-current")
    if not branch:
        return "detached"
    remote = git("config", "--get", f"branch.{branch}.remote")
    ref = git("config", "--get", f"branch.{branch}.merge")
    if not ref.startswith("refs/heads/"):
        raise ValueError("未知上游分支")
    line = git("ls-remote", "--exit-code", "--", remote, ref)
    sha = line.split()[0]
    try:
        git("merge-base", "--is-ancestor", sha, "HEAD")
        return "current"
    except ValueError:
        return "sync_required"


def first_review(history, current):
    """Keep the latest change for each affected area, including earlier withdrawals."""
    seen = defaultdict(set)
    # Compare historical rows directly with HEAD. Each area sees the most
    # recent differing annotation, never a superseded intermediate "after".
    for commit in history[1:]:
        for event in compare(at(commit), current):
            uid = event["asset_id"]
            missing = set(event["areas"]) - seen[uid]
            seen[uid].update(missing)
            if missing:
                yield dict(event, pending_in=sorted(missing))
    for event in compare({}, current):
        if event["asset_id"] not in seen:
            yield dict(event, action="inventory")


def queue(since=None, area=None):
    head = revision("HEAD")
    current = at(head)
    places = versioned(head, MAP)
    features = indexed(places["features"] + places.get("places", []))
    valid = {v["area"] for v in features.values()} | {UNASSIGNED}
    if area and area not in valid:
        raise ValueError("请指定建模目录名 " + ", ".join(sorted(valid)))
    dirty = bool(git("status", "--porcelain", "--", INDEX, MAP, REVIEWS))
    history = git(
        "log", "--first-parent", "--format=%H", head, "--", INDEX, MAP
    ).splitlines()
    # The map once existed without a catalog. Treat the initial catalog
    # as inventory, not a mass upload against the previous map-only commit.
    first = git(
        "log",
        "--first-parent",
        "--diff-filter=A",
        "-1",
        "--format=%H",
        head,
        "--",
        INDEX,
    )
    if first in history:
        history = history[: history.index(first) + 1]
    latest = set()
    if len(history) > 1:
        latest = {e["asset_id"] for e in compare(at(history[1]), current)}
    base = revision(since) if since else None
    states = {}
    groups = defaultdict(list)
    paths = set(git("ls-tree", "-r", "--name-only", head, "--", REVIEWS).splitlines())
    for zone in sorted([area] if area else valid):
        path = f"{REVIEWS}/{zone}.json"
        ref = base
        state = "explicit" if base else "unreviewed"
        if not base and path in paths:
            ref = versioned(head, path)["through"]
            try:
                ref = revision(ref)
                git("merge-base", "--is-ancestor", ref, head)
                state = "reviewed"
            except ValueError:
                ref = None
                state = "baseline_unavailable"
        states[zone] = dict(status=state, through=ref)
        groups[ref].append(zone)
    pending = []
    for ref, zones in groups.items():
        if ref:
            events = compare(at(ref), current)
        else:
            events = first_review(history, current)
        for e in events:
            affected = sorted(set(e.get("pending_in", e["areas"])).intersection(zones))
            if not affected:
                continue
            pending.append(
                dict(
                    e, pending_in=affected, through=ref, recent=e["asset_id"] in latest
                )
            )
    pending.sort(key=lambda e: (not e["recent"], e["file"]))
    return dict(
        head=head,
        dirty=dirty,
        latest_index_commit=history[0] if history else None,
        shallow=git("rev-parse", "--is-shallow-repository") == "true",
        reviews=states,
        pending=pending,
    )


def mark(area, through):
    if not through or revision("HEAD") != through:
        raise ValueError("请用刚刚检查过的完整 HEAD，更新后请重新检查")
    report = queue(area=area)
    if report["dirty"] or report["head"] != through:
        raise ValueError("请先提交索引、地图或已有复核记录，再重新检查")
    if area == UNASSIGNED or not report["pending"]:
        raise ValueError("该区域没有可确认的待复核记录")
    path = ROOT / REVIEWS / (area + ".json")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(dict(through=through), indent=2) + "\n", encoding="utf8")
    print("已生成区域复核记录，请随建模提交", path.relative_to(ROOT))


def show(report):
    print("HEAD", report["head"], "| 待核", len(report["pending"]))
    if "upstream" in report:
        print("上游检查", report["upstream"])
    if report["dirty"]:
        print("注意：只读当前提交，存在未提交的索引、地图或复核文件")
    if report["shallow"]:
        print("浅克隆，历史可能不全")
    buckets = defaultdict(list)
    for event in report["pending"]:
        for area in event["pending_in"]:
            roles = set().union(
                *(
                    v["impacts"].get(area, [])
                    for v in [event["before"], event["after"]]
                    if v
                )
            )
            buckets[area].append((event, roles))
    for area, items in sorted(buckets.items()):
        print(area, report["reviews"][area]["status"], len(items), "项")
        for e, roles in items:
            if (
                len(report["reviews"]) > 1
                and not e["recent"]
                and e["action"] == "inventory"
                and "local" not in e
            ):
                continue
            print(
                " ",
                e["action"],
                e["file"],
                ",".join(sorted(roles)),
                ",".join(e["fields"]),
                " ".join((e["after"] or e["before"])["details"]),
                e.get("local", ""),
            )


def report_for(since=None, area=None, check_upstream=False, root=None):
    report = queue(since, area)
    if check_upstream:
        try:
            report["upstream"] = upstream()
        except ValueError:
            report["upstream"] = "unknown"
    if root:
        files = Files(root)
        for e in report["pending"]:
            if e["after"]:
                uid = e["asset_id"]
                e["local"] = files.find(
                    {"path": e["file"]}, uid if uid.startswith("a-") else None
                )
    return report
