"""Resolve logical names under a user-selected directory. Never guess a duplicate."""

import hashlib
import os
import unicodedata
from pathlib import Path
from collections import defaultdict


def key(name):
    return unicodedata.normalize(
        "NFC", str(name).replace("\\", "/").rsplit("/", 1)[-1]
    ).casefold()


def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def fail(error):
    raise error


class Files:
    def __init__(self, root):
        self.root = Path(root).resolve(strict=True)
        if not self.root.is_dir():
            raise NotADirectoryError(root)
        self.names = defaultdict(list)
        for folder, dirs, files in os.walk(self.root, onerror=fail):
            dirs[:] = sorted(
                d
                for d in dirs
                if d not in (".git", "@eaDir", "__MACOSX")
                and not getattr(os.path, "isjunction", lambda p: False)(
                    Path(folder) / d
                )
            )
            for name in sorted(files):
                path = Path(folder) / name
                if not path.is_symlink() and path.is_file():
                    self.names[key(name)].append(path)

    def find(self, asset, uid=None):
        matches = self.names.get(key(asset["path"]), [])
        if not matches:
            return {"status": "missing"}
        if uid:
            for path in matches:
                if asset_id(digest(path)) == uid:
                    return {"status": "verified", "path": str(path)}
            return {"status": "mismatch", "candidates": [str(p) for p in matches]}
        if len(matches) == 1:
            return {"status": "name", "path": str(matches[0])}
        if asset.get("sha256"):
            verified = [p for p in matches if digest(p) == asset["sha256"]]
            if verified:
                return {"status": "verified", "path": str(verified[0])}
        return {"status": "ambiguous", "candidates": [str(p) for p in matches]}


def asset_id(sha256):
    """Identity belongs to the shared rendition, independent of local naming."""
    return "a-" + hashlib.sha256(b"hhuc-v1:" + bytes.fromhex(sha256)).hexdigest()[:32]
