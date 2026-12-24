"""Package the local viewer. The pinned Three.js runtime is the only download."""
import base64
import hashlib
import io
import json
from pathlib import Path
import shutil
import tarfile
import urllib.request

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = ROOT / "build/library-web"
DIST = "https://registry.npmjs.org/three/-/three-0.160.1.tgz"
SHA = "Bgl2wPJypDOZ1stAxwfWAcJ0WQf7QzlptsxkjYiURPz+n5k4RBDLsq+6f9Y75TYxn6aHLcWz+JNmwTOXWrQTBQ=="


def runtime():
    if (OUT / "three.min.js").is_file() and (OUT / "THREE-LICENSE.txt").is_file():
        return
    with urllib.request.urlopen(DIST, timeout=50) as remote:
        data = remote.read()
    if base64.b64encode(hashlib.sha512(data).digest()).decode() != SHA:
        raise ValueError("Unexpected Three.js archive")
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as archive:
        for src, dest in [("build/three.min.js", "three.min.js"), ("LICENSE", "THREE-LICENSE.txt")]:
            (OUT / dest).write_bytes(archive.extractfile("package/" + src).read())


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    runtime()
    for name in ("index.html", "viewer.js", "viewer.css", "lighting.js"):
        shutil.copyfile(HERE / name, OUT / name)
    with (OUT / "geometry.js").open(encoding="utf8") as stream:
        scene = json.loads(stream.readline().split("=", 1)[1].strip()[:-1])
    plants = [name for group in scene["objects"] if group["kind"] == "plant" or any(word in group["items"][0][0] for word in ("雪松","高柏","造型树","shrub.")) for name, _ in group["items"]]
    (OUT / "plants.json").write_text(json.dumps(plants, ensure_ascii=False), "utf8")
    # All image inputs stay local. Embedded data URLs work with file:// WebGL.
    prints = ROOT / "areas/library/rooms/inputs/prints"
    images = {p.stem: p for p in prints.glob("*.jpg")}
    images["asphalt"] = ROOT / "assets/materials/asphalt_02_diff_1k.jpg"
    images["grass"] = ROOT / "assets/materials/grass_ground_diff_1k.jpg"
    images["leaves"] = ROOT / "assets/materials/jacaranda_tree_leaves_alpha_1k.png"
    images["bark"] = ROOT / "assets/materials/tree_small_02_diff_1k.jpg"
    images["concrete"] = ROOT / "assets/materials/concrete_pavement_02_diff_1k.jpg"
    with (OUT / "images.js").open("w", encoding="utf8") as target:
        target.write("window.HHUC_IMAGES = {\n")
        for key, path in sorted(images.items()):
            data = base64.b64encode(path.read_bytes()).decode()
            mime = "png" if path.suffix == ".png" else "jpeg"
            target.write(f"'{key}':'data:image/{mime};base64,{data}',\n")
        target.write("};\n")
        sky = ROOT / "assets/environment/kloofendal_48d_partly_cloudy_2k.hdr"
        target.write("window.HHUC_SKY='" + base64.b64encode(sky.read_bytes()).decode() + "';\n")
        target.write("window.HHUC_ACCESS='" + base64.b64encode((OUT/"sky-access.bin").read_bytes()).decode() + "';\n")
    print("Offline viewer:", OUT / "index.html")


if __name__ == "__main__":
    main()
