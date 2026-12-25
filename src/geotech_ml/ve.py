"""Kiểu hình vẽ dùng chung. Màu gắn với vai trò, giống nhau ở mọi notebook."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt

GOC = next(p for p in Path(__file__).resolve().parents if (p / "pyproject.toml").exists())
HINH = GOC / "reports" / "figures"

SO_LIEU = "#8a8a8a"  # số liệu đo
VAT_LY = "#f47230"  # công thức hoặc mô hình vật lý (Azzouz, Terzaghi)
HOC_MAY = "#257de0"  # mô hình học từ số liệu
LAI = "#00b894"  # mô hình lai vật lý và học máy
MO = "#c9c9c9"  # đường phụ


def kieu_hinh() -> None:
    """Đặt kiểu mặc định cho mọi hình trong notebook."""
    plt.rcParams.update(
        {
            "figure.figsize": (6.4, 4.0),
            "figure.dpi": 90,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.grid": True,
            "axes.axisbelow": True,
            "axes.titlesize": 11,
            "axes.titlelocation": "left",
            "grid.color": "#ececec",
            "grid.linewidth": 0.8,
            "lines.linewidth": 2,
            "legend.frameon": False,
            "font.size": 10,
        }
    )


def luu_hinh(ten: str, fig=None) -> None:
    """Lưu hình đang vẽ vào reports/figures."""
    fig = fig or plt.gcf()
    HINH.mkdir(parents=True, exist_ok=True)
    fig.savefig(HINH / ten, dpi=150, bbox_inches="tight")
    print("Đã lưu reports/figures/" + ten)
