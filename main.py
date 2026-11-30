import hashlib
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.txt")

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(OUT_DIR, exist_ok=True)
DST = os.path.join(OUT_DIR, "entry.txt")

shutil.copyfile(SRC, DST)

src_size = os.path.getsize(SRC)
dst_size = os.path.getsize(DST)
assert dst_size == src_size, f"size mismatch: {dst_size} != {src_size}"

src_hash = sha256(SRC)
dst_hash = sha256(DST)
assert dst_hash == src_hash, f"sha256 mismatch: {dst_hash} != {src_hash}"

print(f"Wrote {DST} ({dst_size} bytes, sha256 {dst_hash})")
