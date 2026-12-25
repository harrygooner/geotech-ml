"""Xem tiến độ: đếm ô chấm đã đạt trong các notebook đã lưu.

    uv run python -m geotech_ml.tien_do
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

GOC = next(p for p in Path(__file__).resolve().parents if (p / "pyproject.toml").exists())


def dem(duong_dan: Path) -> tuple[int, int]:
    """Trả về (số bài đạt, tổng số bài) dựa vào kết quả đã lưu trong notebook."""
    nb = json.loads(duong_dan.read_text(encoding="utf-8"))
    dat = tong = 0
    for o in nb["cells"]:
        if o["cell_type"] != "code" or not re.search(r"^kiem\(", "".join(o["source"]), re.M):
            continue
        tong += 1
        chu = "".join("".join(ra.get("text", "")) for ra in o.get("outputs", []))
        dat += "✅" in chu
    return dat, tong


def main() -> None:
    sys.stdout.reconfigure(errors="replace")  # terminal Windows cũ có thể không in được mọi ký tự
    for duong_dan in sorted((GOC / "notebooks").glob("[0-9][0-9]_*.ipynb")):
        dat, tong = dem(duong_dan)
        if tong:
            thanh = "█" * round(10 * dat / tong)
            print(f"{duong_dan.stem[:48]:50s} {thanh:10s} {dat:2d}/{tong}")


if __name__ == "__main__":
    main()
