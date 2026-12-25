"""Kiểm tra module cố kết. Chạy: uv run pytest"""

import numpy as np
import pytest

from geotech_ml import co_ket


def goi(ham, *doi_so, **ten_doi_so):
    """Gọi hàm; nếu hàm chưa viết thì bỏ qua bài kiểm tra thay vì báo hỏng."""
    ket_qua = ham(*doi_so, **ten_doi_so)
    if ket_qua is None or ket_qua is Ellipsis:
        pytest.skip(f"{ham.__name__} chưa viết (tuần 15)")
    return ket_qua


@pytest.mark.parametrize(("Tv", "U"), [(0.197, 0.50), (0.848, 0.90)])
def test_hai_gia_tri_trong_sach(Tv, U):
    assert float(goi(co_ket.U_giai_tich, Tv)) == pytest.approx(U, abs=0.002)


def test_U_tang_dan_tu_0_den_1():
    U = goi(co_ket.U_giai_tich, np.linspace(0, 5, 200))
    assert abs(U[0]) < 0.005
    assert np.all(np.diff(U) > 0)
    assert U[-1] == pytest.approx(1.0, abs=1e-4)


def test_fdm_lech_duoi_1_phan_tram():
    Tv, U = goi(co_ket.giai_fdm, 1.0)
    dung = goi(co_ket.U_giai_tich, Tv)
    assert np.max(np.abs(U - dung)) < 0.01


def test_mot_buoc_giu_bien():
    u = np.ones(11)
    moi = goi(co_ket.mot_buoc, u, 0.4)
    assert moi[0] == 0
    assert moi[-1] == pytest.approx(1.0)
    assert u[0] == 1, "hàm không được sửa mảng đầu vào"


def test_do_lun_gioi_han():
    S = goi(co_ket.do_lun, np.array([0.0, 1e4]), 0.6, 3.0, 3.0)
    assert S[0] == pytest.approx(0.0, abs=0.003)
    assert S[1] == pytest.approx(0.6, abs=1e-6)


def test_duong_tham_gap_doi_thi_cham_gap_bon():
    t = np.array([0.2, 0.7, 1.5])
    ngan = goi(co_ket.do_lun, t, 0.6, 3.0, 2.0)
    dai = goi(co_ket.do_lun, 4 * t, 0.6, 3.0, 4.0)
    assert np.allclose(ngan, dai)
