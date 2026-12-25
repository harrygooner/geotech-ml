"""Ô tự chấm dùng chung cho các notebook của lộ trình 20 tuần.

Cách dùng trong notebook:

    kiem("Bài 1", lambda: so_dong == 3, "Nhớ dùng .abs() trước khi so sánh.")

Kết quả hiện ra:
    ✅ đúng    ❌ chưa đúng, kèm gợi ý    ⏳ chưa làm (còn dấu ... hoặc chưa chạy ô)

`kiem` không bao giờ làm notebook dừng lại: mọi lỗi khi chấm đều hiện thành lời.
"""

from __future__ import annotations

import hashlib
import io
import tokenize
import types
from collections.abc import Callable

_KET_QUA: dict[str, str] = {}


def kiem(ten: str, dieu_kien: Callable[[], object], goi_y: str = "") -> None:
    """Chấm một bài. `dieu_kien` là hàm không tham số, trả về True nếu đúng."""
    try:
        dung = dieu_kien()
    except NameError as loi:
        _ghi(ten, "⏳", f"Chưa có {loi.name!r}. Chạy ô bài làm ở trên trước đã.")
        return
    except Exception as loi:  # noqa: BLE001
        cho_trong = _ten_con_trong(dieu_kien)
        if cho_trong or "ellipsis" in str(loi).lower():
            _ghi(ten, "⏳", _loi_nhan_cho_trong(cho_trong))
        else:
            _ghi(ten, "❌", f"Chưa chấm được ({type(loi).__name__}: {loi}). {goi_y}")
        return
    if _la_dung(dung):
        _ghi(ten, "✅", "Đúng")
        return
    cho_trong = _ten_con_trong(dieu_kien)
    if cho_trong or dung is Ellipsis or dung is None:
        _ghi(ten, "⏳", _loi_nhan_cho_trong(cho_trong))
    else:
        _ghi(ten, "❌", f"Chưa đúng. {goi_y}")


def tong_ket() -> None:
    """In số bài đã đạt trong notebook đang mở."""
    dat = [t for t, d in _KET_QUA.items() if d == "✅"]
    con = [t for t, d in _KET_QUA.items() if d != "✅"]
    print(f"Đạt {len(dat)}/{len(_KET_QUA)} bài.")
    if con:
        print("Còn lại:", ", ".join(con))
    else:
        print("Xong hết. Viết tóm tắt vào notes/, rồi commit và cập nhật tiến độ.")


def trac_nghiem(ma: str, tra_loi: dict[int, str], xem_lai: dict[int, str]) -> None:
    """Chấm trắc nghiệm. `tra_loi` có dạng {1: "b", 2: "a"}.

    Đáp án được lưu dưới dạng băm để không lỡ mắt nhìn thấy khi đọc code.
    """
    dung = 0
    for cau, noi_xem in xem_lai.items():
        chu = tra_loi.get(cau, "")
        if chu is Ellipsis or not str(chu).strip():
            print(f"⏳ Câu {cau}: chưa trả lời")
        elif _bam(ma, cau, str(chu)) == _DAP_AN[ma][cau]:
            dung += 1
            print(f"✅ Câu {cau}")
        else:
            print(f"❌ Câu {cau}: xem lại {noi_xem}")
    _KET_QUA[f"Trắc nghiệm {ma}"] = "✅" if dung == len(xem_lai) else "❌"
    print(f"Đúng {dung}/{len(xem_lai)} câu.")


def _ghi(ten: str, dau: str, loi_nhan: str) -> None:
    _KET_QUA[ten] = dau
    print(f"{dau} {ten}: {loi_nhan}")


def _la_dung(gia_tri: object) -> bool:
    if gia_tri is Ellipsis or gia_tri is None:
        return False
    try:
        return bool(gia_tri)
    except Exception:  # noqa: BLE001 - ví dụ mảng NumPy nhiều phần tử
        return False


def _loi_nhan_cho_trong(ten: list[str]) -> str:
    return f"Còn chỗ ... chưa điền ({', '.join(ten)})." if ten else "Còn chỗ ... chưa điền."


def _ten_con_trong(ham: Callable) -> list[str]:
    """Tên các biến, hàm mà ô chấm dùng tới nhưng vẫn còn dấu ..."""
    ma = getattr(ham, "__code__", None)
    if ma is None:
        return []
    bien = ham.__globals__
    ten = [t for t in dict.fromkeys(_moi_ten(ma)) if t in bien and _con_trong(bien[t])]
    if not ten and _so_cho_trong_o_truoc():
        ten = ["ô bài làm ngay trên"]
    return ten


def _so_cho_trong_o_truoc() -> int:
    """Đếm dấu ... trong ô vừa chạy ngay trước ô chấm (chỉ có trong Jupyter)."""
    try:
        from IPython import get_ipython

        o_da_chay = get_ipython().user_ns["In"]
        ma = o_da_chay[-2] if len(o_da_chay) >= 2 else ""
        tu = tokenize.generate_tokens(io.StringIO(ma).readline)
        return sum(t.type == tokenize.OP and t.string == "..." for t in tu)
    except Exception:  # noqa: BLE001 - không ở trong Jupyter hoặc ô có lệnh !shell
        return 0


def _moi_ten(ma: types.CodeType) -> list[str]:
    ten = list(ma.co_names)
    for hang in ma.co_consts:
        if isinstance(hang, types.CodeType):
            ten += _moi_ten(hang)
    return ten


def _con_trong(vat: object) -> bool:
    if vat is Ellipsis:
        return True
    if isinstance(vat, types.FunctionType):
        return vat.__module__ == "__main__" and _ma_con_trong(vat.__code__)
    if isinstance(vat, type) and vat.__module__ == "__main__":
        return any(_con_trong(v) for v in vars(vat).values())
    if isinstance(vat, dict):
        return any(v is Ellipsis for v in vat.values())
    if isinstance(vat, (list, tuple)):
        return any(v is Ellipsis for v in vat)
    return False


def _ma_con_trong(ma: types.CodeType) -> bool:
    return any(
        h is Ellipsis or (isinstance(h, types.CodeType) and _ma_con_trong(h)) for h in ma.co_consts
    )


def _bam(ma: str, cau: int, chu: str) -> str:
    return hashlib.sha256(f"{ma}-{cau}-{chu.strip().lower()}".encode()).hexdigest()[:12]


_DAP_AN: dict[str, dict[int, str]] = {
    "t11": {
        1: "ec1f08a64305",
        2: "81917286d10a",
        3: "6d166e903702",
        4: "74a09723bb56",
        5: "432952d49cec",
        6: "56a42c8c6f07",
        7: "95183700b856",
        8: "54ac1e4e18a4",
        9: "f88910c69fdd",
        10: "403671b26aa9",
    },
    "t20": {
        1: "9d087cdc90bc",
        2: "8cb286ac4be8",
        3: "0a0bc71702f8",
        4: "688343f10d73",
        5: "d09d059fcd00",
        6: "400707845392",
        7: "df63f7d88a56",
        8: "b1b9be380ba0",
        9: "dc742dc2cc66",
        10: "69209e8525b0",
        11: "34369e16c876",
        12: "b15b49a4b46f",
    },
}
