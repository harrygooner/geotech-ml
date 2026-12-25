"""Bản mẫu của geotech_ml/co_ket.py. Chỉ mở sau khi đã tự làm tuần 15."""

from __future__ import annotations

import numpy as np


def U_giai_tich(Tv, so_hang: int = 200):
    """Độ cố kết trung bình theo lời giải chuỗi của Terzaghi, u0 đều theo chiều sâu."""
    Tv = np.asarray(Tv, dtype=float)
    M = np.pi * (2 * np.arange(so_hang) + 1) / 2
    return 1 - np.sum(2 / M**2 * np.exp(-(M**2) * Tv[..., None]), axis=-1)


def mot_buoc(u, r):
    """Một bước sai phân hiện. Biên trên thoát nước (u = 0), biên dưới không thấm."""
    moi = u.copy()
    moi[1:-1] = u[1:-1] + r * (u[2:] - 2 * u[1:-1] + u[:-2])
    moi[-1] = u[-1] + 2 * r * (u[-2] - u[-1])
    moi[0] = 0.0
    return moi


def giai_fdm(Tv_cuoi: float, nz: int = 41, r: float = 0.4, u0=None):
    """Giải cố kết 1D bằng sai phân hữu hạn, trả về (mảng Tv, mảng U)."""
    dz = 1 / (nz - 1)
    u = np.ones(nz) if u0 is None else np.asarray(u0, dtype=float).copy()
    ban_dau = np.trapezoid(u, dx=dz)
    u[0] = 0.0
    so_buoc = int(np.ceil(Tv_cuoi / (r * dz**2)))
    Tv, U = [0.0], [0.0]
    for n in range(1, so_buoc + 1):
        u = mot_buoc(u, r)
        Tv.append(n * r * dz**2)
        U.append(1 - np.trapezoid(u, dx=dz) / ban_dau)
    return np.array(Tv), np.array(U)


def do_lun(t, S_vc, cv, H):
    """Độ lún cố kết tại thời điểm t. S_vc: độ lún cuối; H: chiều dài đường thấm."""
    return S_vc * U_giai_tich(cv * np.asarray(t, dtype=float) / H**2)
