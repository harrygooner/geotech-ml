"""Số liệu giả lập dùng để học. Mọi hình vẽ từ các hàm này phải ghi rõ "số liệu giả lập"."""

from __future__ import annotations

import numpy as np
import polars as pl


def nhieu_site(so_site: int = 12, mau_moi_site: int = 25, seed: int = 4) -> pl.DataFrame:
    """Bảng Cc của nhiều công trường, mỗi nơi có một độ lệch riêng mà các chỉ tiêu không nói ra.

    Trong mỗi site, Cc = dốc * (e - 0,25) + lệch của site + nhiễu.
    """
    rng = np.random.default_rng(seed)
    khoi = []
    for s in range(so_site):
        e_tb, LL_tb, PL_tb = rng.uniform(0.8, 2.0), rng.uniform(40, 110), rng.uniform(20, 38)
        lech, doc = rng.normal(0, 0.08), 0.40 + rng.normal(0, 0.06)
        e = rng.normal(e_tb, 0.12, mau_moi_site)
        LL = rng.normal(LL_tb, 4, mau_moi_site)
        PL = rng.normal(PL_tb, 2, mau_moi_site)
        Cc = doc * (e - 0.25) + lech + rng.normal(0, 0.03, mau_moi_site)
        khoi.append(
            pl.DataFrame({"site": [f"S{s + 1:02d}"] * mau_moi_site, "PL": PL, "LL": LL, "e": e, "Cc": Cc})
        )
    return pl.concat(khoi)


# Nền đắp giả lập dùng cho tuần 16 đến 19: lớp sét 6 m, thoát nước hai mặt
H_NEN = 3.0  # chiều dài đường thấm (m)
S_VC_THAT = 0.60  # độ lún cố kết cuối cùng (m)
CV_THAT = 3.0  # hệ số cố kết hiện trường (m²/năm)
# Kết quả thí nghiệm trong phòng: trung vị và độ lệch chuẩn của ln
THI_NGHIEM = {"S_vc": (0.70, 0.25), "cv": (2.0, 0.50)}


def lun_that(t: np.ndarray, tu_bien: float = 0.0) -> np.ndarray:
    """Đường lún thật của nền giả lập (m). `tu_bien` là hệ số lún từ biến theo log10 thời gian."""
    t = np.asarray(t, dtype=float)
    M = np.pi * (2 * np.arange(200) + 1) / 2
    U = 1 - np.sum(2 / M**2 * np.exp(-(M**2) * CV_THAT * t[..., None] / H_NEN**2), axis=-1)
    return S_VC_THAT * U + tu_bien * np.log10(1 + t / 0.5)


def quan_trac_lun(
    so_thang: int = 36, nhieu: float = 0.005, seed: int = 0, tu_bien: float = 0.0
) -> tuple[np.ndarray, np.ndarray]:
    """Số đo lún mỗi tháng một lần: trả về (t tính bằng năm, S tính bằng mét), có nhiễu đo."""
    t = np.arange(1, so_thang + 1) / 12
    rng = np.random.default_rng(seed)
    return t, lun_that(t, tu_bien) + rng.normal(0, nhieu, so_thang)


# Bài thi cuối (tuần 20). Đừng đọc phần dưới trước khi nộp dự báo.
_MA_DE = 2028


def _nen_bi_mat(i: int) -> dict:
    rng = np.random.default_rng(_MA_DE + i)
    S_tn, cv_tn = rng.uniform(0.4, 1.2), rng.uniform(1.0, 4.0)
    return {
        "H": float(rng.choice([2.0, 3.0, 4.0])),
        "so_thang": int(rng.integers(9, 22)),
        "S_tn": round(float(S_tn), 2),
        "cv_tn": round(float(cv_tn), 1),
        "S_vc": float(S_tn * np.exp(rng.normal(0, 0.22))),
        "cv": float(cv_tn * np.exp(rng.normal(0, 0.40))),
        "tu_bien": float(rng.uniform(0.02, 0.07)),
        "nhieu": rng.normal(0, 0.005, 60),
    }


def _lun(b: dict, t: np.ndarray) -> np.ndarray:
    M = np.pi * (2 * np.arange(200) + 1) / 2
    U = 1 - np.sum(2 / M**2 * np.exp(-(M**2) * b["cv"] * t[..., None] / b["H"] ** 2), axis=-1)
    return b["S_vc"] * U + b["tu_bien"] * np.log10(1 + t / 0.5)


def de_thi() -> list[dict]:
    """Tám nền đắp, mỗi nền có số đo lún vài tháng đầu và kết quả thí nghiệm. Cần dự báo lún tại 5 năm."""
    de = []
    for i in range(8):
        b = _nen_bi_mat(i)
        t = np.arange(1, b["so_thang"] + 1) / 12
        de.append(
            {
                "ten": f"Nền {i + 1}",
                "H": b["H"],
                "t": t,
                "S": _lun(b, t) + b["nhieu"][: len(t)],
                "thi_nghiem": {"S_vc": (b["S_tn"], 0.25), "cv": (b["cv_tn"], 0.50)},
            }
        )
    return de


def cham_bai_thi(du_bao: list[tuple[float, float]]) -> dict:
    """Chấm khoảng dự báo 90% của độ lún tại 5 năm: số nền phủ đúng và bề rộng trung bình (m)."""
    if len(du_bao) != 8:
        raise ValueError("Cần đúng 8 khoảng dự báo, mỗi nền một cặp (cận dưới, cận trên).")
    that = [float(_lun(_nen_bi_mat(i), np.array([5.0]))[0]) for i in range(8)]
    phu = [a <= s <= b for (a, b), s in zip(du_bao, that, strict=True)]
    return {
        "so_nen_phu_dung": int(sum(phu)),
        "be_rong_trung_binh": float(np.mean([b - a for a, b in du_bao])),
        "chi_tiet": [
            {"nen": f"Nền {i + 1}", "that": round(s, 3), "phu": p} for i, (s, p) in enumerate(zip(that, phu, strict=True))
        ],
    }
