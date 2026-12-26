"""Pack RGB tiles without depending on an external image library."""
import struct
import tempfile
import zlib
from pathlib import Path


def metric_image(prefix, label, channel, values):
    def chunk(tag, buf):
        return struct.pack(">I", len(buf)) + tag + buf + struct.pack(">I", zlib.crc32(tag + buf))

    a = np.rint(np.clip(values, 0, 1) * 255).astype("uint8")
    if a.ndim == 2:
        a = np.repeat(a[:, :, None], 3, axis=2)
    h, w = a.shape[:2]
    raw = b"".join(b"\0" + row.tobytes() for row in a[::-1])
    data = (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(raw, 3)) + chunk(b"IEND", b""))
    with tempfile.TemporaryDirectory() as folder:
        name = prefix + "_" + label + "_" + channel + ".png"
        path = Path(folder) / name
        path.write_bytes(data)
        image = bpy.data.images.load(str(path), check_existing=False)
        if channel != "D":
            image.colorspace_settings.name = "Non-Color"
        image.pack()
        image.filepath_raw = "//" + name
    return image
