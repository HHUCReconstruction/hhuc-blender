"""CLI for the campus reference workflow. Run with python -m tools.references."""

import argparse
import json
from pathlib import Path
import sys

from tools.references import align, changes, editor, intake, multiview, places, query
from tools.references.media import Files


def parser():
    cli = argparse.ArgumentParser(
        prog="python -m tools.references", description="校园重建 · 地图、影像和机位校验"
    )
    commands = cli.add_subparsers(dest="command", required=True)

    def command(name, help_text):
        return commands.add_parser(
            name, help=help_text, description=help_text, allow_abbrev=False
        )

    def output(p):
        p.add_argument("--json", action="store_true", help="输出 JSON")

    p = command("locate", "定位标准地点并返回 Blender 近似中心和建模目录")
    p.add_argument("target", metavar="地点")
    output(p)

    def filters(p):
        p.add_argument("--area", help="地点、分区或建模目录")
        p.add_argument("--text", default="")
        output(p)

    filters(command("map", "按地点或分区展开校园地图"))
    p = command("search", "按主体、机位、方向、细节检索实拍")
    filters(p)
    p.add_argument("--catalog", type=Path)
    p.add_argument("--root", type=Path, help="递归匹配本机素材")
    p.add_argument("--camera", help="标注的拍摄区域")
    p.add_argument("--subject", help="标注的画面主体")
    p.add_argument("--facing", type=float)
    p.add_argument("--tolerance", type=float, default=22.5)
    p.add_argument(
        "--role", choices=["subject", "camera", "candidate", "inside", "axis"]
    )

    p = command("check", "检查地图、索引和历史名称")
    p.add_argument("--against", help="已有地图版本，例如 HEAD")
    output(p)
    p = command("changes", "检查各区新增、撤回、改标的影像证据")
    p.add_argument("--area", help="建模分区目录名")
    p.add_argument("--since")
    p.add_argument("--check-upstream", action="store_true")
    p.add_argument("--root", type=Path, help="核对待复核素材在本机的可用性")
    output(p)
    p = command("review", "记录已完整复核的区域和提交版本")
    p.add_argument("area", metavar="区域目录")
    p.add_argument("--at", required=True, metavar="完整HEAD")

    p = command("import", "导入待标注素材，或用 --finish 应用本批差量")
    source = p.add_mutually_exclusive_group(required=True)
    source.add_argument("root", type=Path, nargs="?")
    source.add_argument("--finish", type=Path, help="应用差量并更新工作区公开索引")
    p.add_argument("--out", type=Path, default=query.ROOT / "build/references")
    p = command("annotate", "为已有素材生成离线标注页")
    p.add_argument("root", type=Path)
    p.add_argument("--catalog", type=Path)
    p = command("apply", "将标注差量应用到新的本地目录文件")
    for name in ("catalog", "patch", "output"):
        p.add_argument(name, type=Path)
    p = command("publish", "生成或更新工作区公开索引，不上传")
    p.add_argument("catalog", type=Path)
    p.add_argument("--update", action="store_true", help="只修改工作区，不提交")

    for name, desc in [
        ("align", "单视角试配与留出误差检查"),
        ("multiview", "多视角联合试配，仅供参考"),
    ]:
        p = command(name, desc)
        source = p.add_mutually_exclusive_group(required=True)
        source.add_argument("input", type=Path, nargs="?")
        source.add_argument("--example", action="store_true", help="打印合成样例")
        output(p)
    return cli


def emit(value):
    print(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False))


def show_rows(rows, as_json):
    if as_json:
        emit(rows)
        return
    for row in rows:
        if "media" not in row:
            print(row["area"], row["id"], row["name"], row.get("confidence", ""))
        else:
            m = row["media"]
            print(
                m["asset"]["path"],
                m["basis"],
                m.get("precision", ""),
                row["matches"],
                " ".join(m.get("details", [])),
                m["note"],
                row.get("local", ""),
            )


def run(args):
    match args.command:
        case "locate":
            emit(places.locate(query.check(), args.target))
        case "map":
            show_rows(
                query.search(query.check(), area=args.area, text=args.text), args.json
            )
        case "search":
            rows = query.search(
                query.check(args.catalog or query.PUBLIC),
                area=args.area,
                role=args.role,
                text=args.text,
                camera=args.camera,
                subject=args.subject,
                facing=args.facing,
                tolerance=args.tolerance,
            )
            if args.root:
                files = Files(args.root)
                for row in rows:
                    m = row["media"]
                    row["local"] = files.find(m["asset"], m.get("asset_id"))
            show_rows(rows, args.json)
        case "check":
            old = (
                changes.versioned(changes.revision(args.against), changes.MAP)
                if args.against
                else None
            )
            emit(places.validate(query.check(query.PUBLIC), old))
        case "changes":
            report = changes.report_for(
                args.since, args.area, args.check_upstream, args.root
            )
            if args.json:
                emit(report)
            else:
                changes.show(report)
        case "review":
            changes.mark(args.area, args.at)
        case "import":
            if args.finish:
                intake.finish(args.out, args.finish)
                print("已更新工作区索引，请核对 git diff 和网盘文件后再提交。")
            else:
                intake.begin(args.root, args.out)
        case "annotate":
            editor.generate(
                args.root.resolve(),
                query.ROOT / "build/references/index.html",
                args.catalog,
            )
        case "apply":
            editor.apply_patch(args.catalog, args.patch, args.output)
        case "publish":
            result = intake.public(query.check(args.catalog))
            if args.update:
                intake.update(args.catalog, result)
            else:
                emit(result)
        case "align" | "multiview":
            example, solve = (
                (align.example, align.solve)
                if args.command == "align"
                else (multiview.sample, multiview.joint)
            )
            if args.example:
                emit(example())
                return 0
            result = solve(json.loads(args.input.read_bytes()))
            emit(result)
            return 0 if result["status"] == "preview_only" else 3
    return 0


def main(argv=None):
    cli = parser()
    args = cli.parse_args(argv)
    try:
        return run(args)
    except (ImportError, OSError, ValueError, KeyError, TypeError, IndexError) as exc:
        cli.error(str(exc))


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    raise SystemExit(main())
