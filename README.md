# geotech-ml

Machine Learning cho địa kỹ thuật.

## Cài đặt (local, dùng uv)

```bash
uv sync
```

`pyproject.toml` và `uv.lock` luôn được commit cùng code để môi trường tái lập được.

## Chạy trên Google Colab

Colab không dùng uv, cần cài thêm ở ô đầu notebook:

```python
!pip install polars fastexcel
```

Từ tuần 2, notebook cần cả thư mục repo (dữ liệu và `src/`), nên trên Colab chạy thêm:

```python
!git clone https://github.com/harrygooner/geotech-ml
%cd geotech-ml
```

## Lộ trình 20 tuần

Chi tiết, ngày và tiêu chí xong từng tuần: [docs/lo_trinh.md](docs/lo_trinh.md).

| Tuần | Nội dung | Notebook |
|---|---|---|
| 1 | Đọc và soát Dataset A | [01_data.ipynb](notebooks/01_data.ipynb), rồi [01_tu_cham.ipynb](notebooks/01_tu_cham.ipynb) |
| 2 | Nhìn dữ liệu trước khi học: biểu đồ, tương quan, bootstrap | [02_kham_pha_du_lieu.ipynb](notebooks/02_kham_pha_du_lieu.ipynb) |
| 3 | Machine learning là gì: chia dữ liệu, thước đo, mô hình mốc, leakage | [03_chia_du_lieu_va_mo_hinh_moc.ipynb](notebooks/03_chia_du_lieu_va_mo_hinh_moc.ipynb) |
| 4 | Hồi quy tuyến tính, gradient descent, Ridge | [04_hoi_quy_tuyen_tinh.ipynb](notebooks/04_hoi_quy_tuyen_tinh.ipynb) |
| 5 | Cây quyết định, overfitting, cross-validation | [05_cay_quyet_dinh_va_cross_validation.ipynb](notebooks/05_cay_quyet_dinh_va_cross_validation.ipynb) |
| 6 | Random Forest: nhiều cây tốt hơn một cây | [06_random_forest.ipynb](notebooks/06_random_forest.ipynb) |
| 7 | Boosting, XGBoost, và so 5 mô hình cho công bằng | [07_boosting_va_so_mo_hinh.ipynb](notebooks/07_boosting_va_so_mo_hinh.ipynb) |
| 8 | Chia theo site, và đem mô hình sang đất nước khác | [08_chia_theo_site_va_set_phan_lan.ipynb](notebooks/08_chia_theo_site_va_set_phan_lan.ipynb) |
| 9 | Mô hình dựa vào đâu, và chắc đến mức nào | [09_giai_thich_va_khoang_du_bao.ipynb](notebooks/09_giai_thich_va_khoang_du_bao.ipynb) |
| 10 | PEML bậc đầu: vật lý làm nền, học máy học phần dư | [10_ngoai_suy_va_mo_hinh_lai.ipynb](notebooks/10_ngoai_suy_va_mo_hinh_lai.ipynb) |
| 11 | Mở test set một lần, viết báo cáo phần A | [11_mo_test_set_va_bao_cao.ipynb](notebooks/11_mo_test_set_va_bao_cao.ipynb) |
| 12 | Mạng nơ-ron tự viết bằng NumPy | [12_mang_no_ron_tu_viet.ipynb](notebooks/12_mang_no_ron_tu_viet.ipynb) |
| 13 | PyTorch: tensor, autograd, vòng lặp huấn luyện | [13_pytorch_co_ban.ipynb](notebooks/13_pytorch_co_ban.ipynb) |
| 14 | Huấn luyện mạng nơ-ron cho đúng | [14_huan_luyen_cho_dung.ipynb](notebooks/14_huan_luyen_cho_dung.ipynb) |
| 15 | Tự viết solver cố kết một chiều | [15_co_ket_1D_sai_phan_huu_han.ipynb](notebooks/15_co_ket_1D_sai_phan_huu_han.ipynb) |
| 16 | Bài toán ngược: từ số đo lún suy ra cv và độ lún cuối | [16_bai_toan_nguoc_tu_so_lieu_lun.ipynb](notebooks/16_bai_toan_nguoc_tu_so_lieu_lun.ipynb) |
| 17 | Bayes và MCMC: kết hợp thí nghiệm trong phòng với số đo lún | [17_bayes_va_mcmc.ipynb](notebooks/17_bayes_va_mcmc.ipynb) |
| 18 | PINN: đưa phương trình cố kết vào loss | [18_pinn.ipynb](notebooks/18_pinn.ipynb) |
| 19 | Gaussian Process, và mô hình cố kết biết mình sai ở đâu | [19_gaussian_process_va_phan_sai_lech.ipynb](notebooks/19_gaussian_process_va_phan_sai_lech.ipynb) |
| 20 | Tổng kết, bài thi cuối, và chuẩn bị dự án | [20_tong_ket_va_bai_thi_cuoi.ipynb](notebooks/20_tong_ket_va_bai_thi_cuoi.ipynb) |

### Cách học mỗi tuần

1. Đọc phần **Học trước** ở đầu notebook.
2. Thay các chỗ `...` bằng code, chạy, rồi chạy ô `kiem(...)`: ✅ đúng, ❌ sai kèm gợi ý, ⏳ chưa điền.
3. Kẹt quá 30 phút thì xem lời giải mẫu trong `loi_giai/` (chỉ giữ trên máy, không đưa lên repo).
4. Trả lời câu hỏi cuối notebook vào `notes/tuan_XX.md`, bằng lời của mình.
5. Commit, rồi đánh dấu trong `docs/lo_trinh.md`.

Xem tiến độ: `uv run python -m geotech_ml.tien_do`

### Thư viện cài thêm khi tới tuần

```bash
uv add torch            # tuần 13; Linux/WSL không có GPU: uv add torch --index pytorch=https://download.pytorch.org/whl/cpu
uv add --dev pytest     # tuần 15
uv add emcee            # tuần 17
```

### Cấu trúc

```
notebooks/          bài học, mỗi tuần một file
notes/              ghi chú tự viết, và bai_da_doc.md
reports/            báo cáo, bảng kết quả, hình
src/geotech_ml/     co_ket.py (tự viết ở tuần 15) và các hàm hỗ trợ
tests/              kiểm tra cho co_ket.py
data/raw/           dữ liệu gốc, không sửa
```

Khung bài (đề, gợi ý, ô chấm, số liệu giả lập) do Claude soạn. Phần code điền vào, ghi chú và báo cáo do Trần Huy Nam Hưng viết.
