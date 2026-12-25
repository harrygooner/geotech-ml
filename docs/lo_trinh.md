# Lộ trình 20 tuần

Mục tiêu: từ chỗ chưa biết học máy tới chỗ tự làm được mô hình lai vật lý + học máy cho dự báo lún, có khoảng tin cậy và có mốc so sánh.

Đánh dấu `[x]` khi xong. Tuần nào xong nghĩa là mọi ô chấm ✅ **và** đã viết `notes/` của tuần đó.

## Giai đoạn 1. Học máy nền tảng, trên số liệu Cc

- [ ] **Tuần 1** (15/2 - 21/2/2027): [Đọc và soát Dataset A](../notebooks/01_data.ipynb)
  - Các con số được ✅ trong [01_tu_cham.ipynb](../notebooks/01_tu_cham.ipynb).
  - Điền xong `docs/data_dictionary_A.md`.
- [ ] **Tuần 2** (22/2 - 28/2): [Nhìn dữ liệu trước khi học: biểu đồ, tương quan, bootstrap](../notebooks/02_kham_pha_du_lieu.ipynb)
  - Có 5 hình có nhãn và đơn vị trong `reports/figures/`.
  - Giải thích được vì sao tương quan cao không có nghĩa là nguyên nhân.
  - Có khoảng tin cậy bootstrap cho một hệ số tương quan.
- [ ] **Tuần 3** (1/3 - 7/3): [Machine learning là gì: chia dữ liệu, thước đo, mô hình mốc, leakage](../notebooks/03_chia_du_lieu_va_mo_hinh_moc.ipynb)
  - Test set được cất riêng, không mở lại cho đến tuần 11.
  - Có sai số của hai mô hình mốc: đoán trung bình (Dummy) và công thức Azzouz.
  - Kể được 3 cách gây leakage, mỗi cách kèm một ví dụ địa kỹ thuật.
- [ ] **Tuần 4** (8/3 - 14/3): [Hồi quy tuyến tính, gradient descent, Ridge](../notebooks/04_hoi_quy_tuyen_tinh.ipynb)
  - Gradient descent tự viết ra cùng hệ số với lời giải có sẵn của NumPy.
  - Giải thích được loss và learning rate bằng lời.
  - Biết vì sao hệ số của PL, LL, PI nhảy lung tung, và Ridge chữa việc đó thế nào.
- [ ] **Tuần 5** (15/3 - 21/3): [Cây quyết định, overfitting, cross-validation](../notebooks/05_cay_quyet_dinh_va_cross_validation.ipynb)
  - Có hình sai số train và validation theo độ sâu của cây (max_depth).
  - Tự viết được K-fold và ghi kết quả dạng MAE = trung bình ± độ lệch.
  - Giải thích được vì sao không tin một lần chia duy nhất.
- [ ] **Tuần 6** (22/3 - 28/3): [Random Forest: nhiều cây tốt hơn một cây](../notebooks/06_random_forest.ipynb)
  - Giải thích được vì sao lấy trung bình nhiều cây lại tốt hơn một cây.
  - Biết Random Forest hơn Ridge và Azzouz bao nhiêu, và hơn có chắc không.
  - Tự chỉ ra được điểm yếu lớn nhất của Random Forest: không đoán ra ngoài những gì đã thấy.
- [ ] **Tuần 7** (29/3 - 4/4): [Boosting, XGBoost, và so 5 mô hình cho công bằng](../notebooks/07_boosting_va_so_mo_hinh.ipynb)
  - Có bảng 5 mô hình trên cùng một cách chia, chưa đụng tới test set.
  - Tự viết được boosting và giải thích nó khác Random Forest ở chỗ nào.
  - Chọn được một mô hình và viết ra lý do.

## Giai đoạn 2. Dùng cho đất chưa từng thấy

- [ ] **Tuần 8** (19/4 - 25/4): [Chia theo site, và đem mô hình sang đất nước khác](../notebooks/08_chia_theo_site_va_set_phan_lan.ipynb)
  - Có hàm chia theo site, kèm `assert` không site nào nằm ở cả hai phía.
  - Có bảng so sai số khi chia ngẫu nhiên với khi chia theo site.
  - Biết mô hình học từ Dataset A làm được gì, không làm được gì trên sét Phần Lan.
- [ ] **Tuần 9** (26/4 - 2/5): [Mô hình dựa vào đâu, và chắc đến mức nào](../notebooks/09_giai_thich_va_khoang_du_bao.ipynb)
  - Nói được mô hình dựa vào biến nào, và điều đó có hợp cơ học đất không.
  - Có khoảng dự báo 90% phủ được khoảng 90% số mẫu, và biết nó hụt ở vùng nào.
- [ ] **Tuần 10** (3/5 - 9/5): [PEML bậc đầu: vật lý làm nền, học máy học phần dư](../notebooks/10_ngoai_suy_va_mo_hinh_lai.ipynb)
  - Có bảng sai số trong và ngoài vùng học (học với e < 1,0; thử với e ≥ 1,2).
  - Tự viết được mô hình lai Azzouz + Random Forest.
  - Giải thích được vì sao mô hình lai không tự động tốt hơn, và cách phanh nó lại.
- [ ] **Tuần 11** (10/5 - 16/5): [Mở test set một lần, viết báo cáo phần A](../notebooks/11_mo_test_set_va_bao_cao.ipynb)
  - Đã chốt mô hình và kỳ vọng trước khi mở test set.
  - Có kết quả trên test set kèm khoảng tin cậy bootstrap.
  - Báo cáo 3 đến 5 trang trong `reports/bao_cao_A.md`, và repo chạy lại được từ đầu.
  - Trả lời đúng phần trắc nghiệm về leakage, overfitting, cross-validation.

## Giai đoạn 3. Deep learning cơ bản

- [ ] **Tuần 12** (5/7 - 11/7): [Mạng nơ-ron tự viết bằng NumPy](../notebooks/12_mang_no_ron_tu_viet.ipynb)
  - Mạng một lớp ẩn tự viết học được đường cong Cc theo e.
  - Gradient tự tính bằng lan truyền ngược khớp với gradient tính bằng số.
  - Giải thích được vì sao thiếu hàm kích hoạt thì mạng chỉ là đường thẳng.
- [ ] **Tuần 13** (12/7 - 18/7): [PyTorch: tensor, autograd, vòng lặp huấn luyện](../notebooks/13_pytorch_co_ban.ipynb)
  - Tự viết được một vòng lặp huấn luyện PyTorch mà không nhìn mẫu.
  - So MLP với Random Forest công bằng, trên cùng một cách chia.
  - Biết MLP làm gì khi ra ngoài vùng học.
- [ ] **Tuần 14** (19/7 - 25/7): [Huấn luyện mạng nơ-ron cho đúng](../notebooks/14_huan_luyen_cho_dung.ipynb)
  - Có hình loss train và validation với 3 learning rate.
  - Tự viết được early stopping, biết dùng weight decay.
  - Kết quả ghi dạng trung bình ± độ lệch qua 5 seed.
  - Nhìn đường loss đoán được mô hình đang mắc lỗi gì.

## Giai đoạn 4. Vật lý + học máy, trên bài toán lún

- [ ] **Tuần 15** (26/7 - 1/8): [Tự viết solver cố kết một chiều](../notebooks/15_co_ket_1D_sai_phan_huu_han.ipynb)
  - Solver sai phân hữu hạn lệch nghiệm Terzaghi dưới 1%.
  - Code nằm trong `src/geotech_ml/co_ket.py` và qua hết bài kiểm tra pytest.
  - Giải thích được vì sao bước thời gian quá lớn thì nghiệm nổ.
- [ ] **Tuần 16** (2/8 - 8/8): [Bài toán ngược: từ số đo lún suy ra cv và độ lún cuối](../notebooks/16_bai_toan_nguoc_tu_so_lieu_lun.ipynb)
  - Tìm lại được cv và độ lún cuối khi có đủ số liệu.
  - Có hình sai số theo số tháng quan trắc cho ba phương pháp.
  - Giải thích được vì sao vài tháng đầu không thể biết độ lún cuối, dù đo rất chính xác.
- [ ] **Tuần 17** (9/8 - 15/8): [Bayes và MCMC: kết hợp thí nghiệm trong phòng với số đo lún](../notebooks/17_bayes_va_mcmc.ipynb)
  - Khoảng tin cậy của mô hình chứa giá trị thật của S_vc và cv.
  - Giải thích được vì sao khi độ cố kết dưới khoảng 60% thì phải có thông số thí nghiệm.
  - Tự viết được Metropolis và biết dùng emcee.
- [ ] **Tuần 18** (16/8 - 22/8): [PINN: đưa phương trình cố kết vào loss](../notebooks/18_pinn.ipynb)
  - Có hình MLP thuần hỏng khi ngoại suy, còn PINN thì không.
  - Có bảng so PINN với solver về sai số và thời gian chạy.
  - Nói được khi nào đáng dùng PINN và khi nào không.
- [ ] **Tuần 19** (23/8 - 29/8): [Gaussian Process, và mô hình cố kết biết mình sai ở đâu](../notebooks/19_gaussian_process_va_phan_sai_lech.ipynb)
  - Tự viết được Gaussian Process và ra cùng kết quả với scikit-learn.
  - Có mô hình lai: phương trình cố kết + GP học phần sai lệch, cho dự báo kèm khoảng tin cậy.
  - So được với mô hình cố kết không có GP, và giải thích vì sao khoảng của nó hẹp mà sai.
- [ ] **Tuần 20** (30/8 - 5/9): [Tổng kết, bài thi cuối, và chuẩn bị dự án](../notebooks/20_tong_ket_va_bai_thi_cuoi.ipynb)
  - Trả lời đúng 12 câu trắc nghiệm tổng hợp.
  - Dự báo được độ lún 5 năm của 8 nền đắp lạ, khoảng 90% phủ đúng ít nhất 7 nền mà không quá rộng.
  - Có đủ 6 bài đọc trong `notes/bai_da_doc.md`, và 1 đến 2 câu hỏi nghiên cứu trong `docs/ke_hoach_du_an.md`.

Giữa tuần 7 và 8 nghỉ hai tuần (5/4 - 18/4). Giữa tuần 11 và 12 nghỉ bảy tuần (17/5 - 4/7).

## Nếu bị trễ

- Bài nào kẹt quá 30 phút thì xem lời giải mẫu, hiểu rồi đi tiếp. Đừng bỏ phần viết `notes/`.
- Bỏ tuần 18 (PINN) trước tiên. Không bỏ tuần 10, 16, 17, 19.
- Tuần 11 và 20 có chỗ để bù.

## Sau tuần 20: dự án

Dùng số liệu quan trắc thật, nên không có notebook soạn sẵn. Kế hoạch điền trong [ke_hoach_du_an.md](ke_hoach_du_an.md).

1. Số liệu và ba mốc: Asaoka, hyperbolic, mô hình cố kết với thông số thí nghiệm.
2. Mô hình lai: cố kết + Gaussian Process, cập nhật Bayes.
3. Báo cáo 4 đến 6 trang, repo chạy lại được từ đầu.
