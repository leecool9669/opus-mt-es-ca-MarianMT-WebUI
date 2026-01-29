from __future__ import annotations

import shutil
import urllib.request
from pathlib import Path

BASE = Path(__file__).resolve().parent
ASSETS = BASE / "assets"
ASSETS.mkdir(parents=True, exist_ok=True)

PROXY = "http://127.0.0.1:18081"
proxy_handler = urllib.request.ProxyHandler({"http": PROXY, "https": PROXY})
opener = urllib.request.build_opener(proxy_handler)


def download(url: str, out_path: Path) -> None:
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with opener.open(req, timeout=60) as resp:
        out_path.write_bytes(resp.read())


if __name__ == "__main__":
    download(
        "https://cdn-thumbnails.hf-mirror.com/social-thumbnails/models/Helsinki-NLP/opus-mt-es-ca.png",
        ASSETS / "model_thumbnail.png",
    )
    download(
        "https://cdn-avatars.hf-mirror.com/v1/production/uploads/1588345309691-5dd96eb166059660ed1ee413.png",
        ASSETS / "author_avatar.png",
    )

    src_capture = Path(
        r"C:\Users\29465\.cursor\projects\c-github-template\agent-tools\0b83546a-95f6-4533-94e2-8ea50eb1bbee.txt"
    )
    shutil.copyfile(src_capture, BASE / "upstream_page_capture.txt")

    print("ok")
