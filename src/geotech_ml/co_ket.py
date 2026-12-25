"""Cố kết thấm một chiều Terzaghi.

File này do bạn viết ở tuần 15: chép các hàm đã chạy đúng trong notebook vào đây,
rồi chạy `uv run pytest`. Các tuần 16 đến 19 sẽ gọi lại file này.
Trong lúc chưa điền, notebook tự dùng bản mẫu (geotech_ml/mau).

Ký hiệu: t (năm), cv (m²/năm), H (m) là chiều dài đường thấm, S_vc (m) là độ lún cố kết cuối cùng.
"""

from __future__ import annotations

import numpy as np  # noqa: F401 - sẽ cần khi bạn điền các hàm


def U_giai_tich(Tv, so_hang: int = 200):
    """Độ cố kết trung bình theo lời giải chuỗi, áp lực lỗ rỗng ban đầu đều theo chiều sâu."""
    ...


def mot_buoc(u, r):
    """Một bước sai phân hiện. Biên trên thoát nước (u = 0), biên dưới không thấm."""
    ...


def giai_fdm(Tv_cuoi: float, nz: int = 41, r: float = 0.4, u0=None):
    """Giải bằng sai phân hữu hạn, trả về (mảng Tv, mảng U)."""
    ...


def do_lun(t, S_vc, cv, H):
    """Độ lún cố kết tại thời điểm t."""
    ...
