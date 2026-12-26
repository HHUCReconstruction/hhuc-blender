"""Shared prints for the gallery frames and display cases, from 24 campus renders."""
from pathlib import Path


def _render_paper():
    filename = "campus_renders.jpg"
    atlas = bpy.data.images.load(str(Path(__file__).resolve().with_name(filename)), check_existing=False)
    atlas.pack()
    atlas.filepath_raw = "//" + filename
    name = "校园渲染 · 走廊画芯与画册"
    bs = mat(name, "ffffff", .52)
    tex = node("TexImage", -450, 180)
    tex.image = atlas
    link(tex.outputs[0], bs.inputs["Base Color"])
    return name


def render_print_uv(number, aspect):
    """Centre-crop a tile to the frame, leaving a gutter on each edge."""
    if not 1 <= number <= 24 or aspect <= 0:
        raise ValueError((number, aspect))
    row, col = divmod(number - 1, 4)
    u, v = (col + .5) / 4, 1 - (row + .5) / 6
    du = .48 / 4 * min(1., aspect / 1.6)
    dv = .48 / 6 * min(1., 1.6 / aspect)
    return [(u-du, v-dv), (u+du, v-dv), (u+du, v+dv), (u-du, v+dv)]


def render_print(x, y, z, width, height, number):
    corners = [(x + i * width, y, z + j * height) for i, j in
               ((-.5, 0), (.5, 0), (.5, 1), (-.5, 1))]
    build(corners, [(0, 1, 2, 3)], render_paper, render_print_uv(number, width / height))


render_paper = _render_paper()
