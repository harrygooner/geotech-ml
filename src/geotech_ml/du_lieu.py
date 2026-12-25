"""Đọc dữ liệu dùng chung cho các notebook, từ tuần 2 trở đi."""

from __future__ import annotations

import hashlib
import urllib.request
from datetime import date
from pathlib import Path

import numpy as np
import polars as pl

GOC = next(p for p in Path(__file__).resolve().parents if (p / "pyproject.toml").exists())
RAW = GOC / "data" / "raw"
PROCESSED = GOC / "data" / "processed"

DAC_TRUNG = ["PL", "LL", "PI", "e", "w"]
MUC_TIEU = "Cc"
SEED_CHIA = 42

_TEN_CHUAN = {"PL_%": "PL", "LL_%": "LL", "PI_%": "PI", "e": "e", "w_%": "w", "Cc": "Cc"}


def doc_dataset_A() -> pl.DataFrame:
    """Dataset A (FGS-Cc/6/1432) với tên cột chuẩn: PL, LL, PI, e, w, Cc."""
    df = pl.read_csv(RAW / "FGS_Cc_6_1432.csv", encoding="utf8-lossy")
    df = df.rename({c: c.lstrip("\ufeff") for c in df.columns})
    return df.rename(_TEN_CHUAN).cast(pl.Float64)


def chia_A() -> tuple[pl.DataFrame, pl.DataFrame]:
    """Chia Dataset A thành train (80%) và test (20%), luôn ra cùng một kết quả."""
    from sklearn.model_selection import train_test_split

    df = doc_dataset_A()
    tr, te = train_test_split(np.arange(df.height), test_size=0.2, random_state=SEED_CHIA)
    return df[tr], df[te]


def train_A() -> pl.DataFrame:
    """Phần train của Dataset A. Từ tuần 4 đến tuần 10 chỉ dùng phần này."""
    return chia_A()[0]


def mo_test_A(ly_do: str) -> pl.DataFrame:
    """Mở test set và ghi lại ngày mở. Chỉ dùng một lần, ở tuần 11."""
    if not isinstance(ly_do, str) or len(ly_do.strip()) < 10:
        raise ValueError("Ghi rõ lý do mở test set (ít nhất 10 ký tự).")
    nhat_ky = GOC / "reports" / "nhat_ky_mo_test.md"
    if not nhat_ky.exists():
        nhat_ky.write_text("# Nhật ký mở test set của Dataset A\n\n", encoding="utf-8")
    with nhat_ky.open("a", encoding="utf-8") as f:
        f.write(f"- {date.today().isoformat()}: {ly_do.strip()}\n")
    so_lan = nhat_ky.read_text(encoding="utf-8").count("\n- ")
    print(f"Đã mở test set {so_lan} lần. Từ lần thứ hai trở đi, kết quả không còn khách quan.")
    return chia_A()[1]


def tach_Xy(df: pl.DataFrame, cot: list[str] | None = None) -> tuple[np.ndarray, np.ndarray]:
    """Đổi bảng Polars thành X (mảng 2 chiều) và y (mảng 1 chiều) cho scikit-learn."""
    return df.select(cot or DAC_TRUNG).to_numpy(), df[MUC_TIEU].to_numpy()


def azzouz(e: np.ndarray) -> np.ndarray:
    """Công thức kinh nghiệm Azzouz và cộng sự (1976): Cc = 0,40 (e - 0,25)."""
    return 0.40 * (np.asarray(e, dtype=float) - 0.25)


# Phụ lục của Löfman & Korkiala-Tanttu (2025), AIMS Geosciences 11(2):343-369, CC BY 4.0
TRANG_PHAN_LAN = "https://doi.org/10.3934/geosci.2025015"
_GOC_PHAN_LAN = "https://aimspress.com//aimspress-upload/article_attachments/aimsgeo/"
FILE_PHAN_LAN = {
    "geosci-11-02-015-s001.xlsx": _GOC_PHAN_LAN + "2025425332317.xlsx",
    "geosci-11-02-015-s002.xlsx": _GOC_PHAN_LAN + "20254253338859.xlsx",
}


def tai_phan_lan() -> list[Path]:
    """Tải hai file phụ lục (148 kB và 73 kB) vào data/raw nếu chưa có, trả về đường dẫn."""
    co = []
    for ten, url in FILE_PHAN_LAN.items():
        dich = RAW / ten
        if not dich.exists():
            try:
                with urllib.request.urlopen(url, timeout=60) as tra_ve:
                    noi_dung = tra_ve.read()
                if not noi_dung.startswith(b"PK"):  # mọi file .xlsx đều bắt đầu bằng PK
                    raise ValueError("nội dung nhận được không phải file Excel")
                dich.write_bytes(noi_dung)
            except Exception as loi:  # noqa: BLE001
                print(f"Không tự tải được {ten} ({type(loi).__name__}: {loi}).")
                print(f"Mở {TRANG_PHAN_LAN}, tải mục Supplements, rồi chép file vào data/raw/.")
                continue
        co.append(dich)
    return co


def sha256(duong_dan: Path) -> str:
    """Mã sha256 của một file, để biết file có bị thay đổi không."""
    return hashlib.sha256(Path(duong_dan).read_bytes()).hexdigest()


def doc_excel_tho(duong_dan: Path) -> dict[str, pl.DataFrame]:
    """Đọc mọi sheet dạng chữ, chưa đoán tiêu đề. Cột tên là column_0, column_1, ..."""
    return pl.read_excel(duong_dan, sheet_id=0, has_header=False, infer_schema_length=0)
