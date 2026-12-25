"""Bản mẫu, dùng tạm khi bạn chưa viết xong module của mình."""

from __future__ import annotations

import numpy as np


def chon_co_ket():
    """Trả về geotech_ml.co_ket của bạn nếu đã đúng, nếu chưa thì trả về bản mẫu."""
    from geotech_ml import co_ket as cua_ban
    from geotech_ml.mau import co_ket as ban_mau

    t = np.array([0.0, 0.1, 0.5, 2.0])
    try:
        if np.allclose(cua_ban.do_lun(t, 0.7, 2.0, 3.0), ban_mau.do_lun(t, 0.7, 2.0, 3.0), atol=2e-3):
            print("Đang dùng src/geotech_ml/co_ket.py của bạn.")
            return cua_ban
    except Exception:  # noqa: BLE001 - chưa điền xong thì dùng bản mẫu
        pass
    print("co_ket.py của bạn chưa xong (tuần 15), tạm dùng bản mẫu.")
    return ban_mau
