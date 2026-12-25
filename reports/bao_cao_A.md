# Dự báo chỉ số nén Cc từ chỉ tiêu vật lý: mô hình học máy so với công thức Azzouz

Trần Huy Nam Hưng, [điền ngày]

## Tóm tắt

[điền 5 đến 7 câu, viết sau cùng: câu hỏi, dữ liệu, cách làm, kết quả chính kèm khoảng tin cậy, giới hạn quan trọng nhất]

## 1. Câu hỏi

[điền: vì sao cần đoán Cc từ chỉ tiêu vật lý, và vì sao phải so với công thức kinh nghiệm chứ không chỉ so các mô hình học máy với nhau]

## 2. Dữ liệu

Dataset A (FGS-Cc/6/1432): 1432 mẫu, 5 đặc trưng PL, LL, PI, e, w. Nguồn và giấy phép: `data/raw/SOURCE.md`.

Những điểm đáng ngờ đã tìm thấy:

- [điền: PI so với LL − PL]
- [điền: tỷ lệ mẫu có độ bão hòa trên 105%, và cách bạn xử lý]
- [điền: phân bố lệch, ít mẫu có e lớn]

## 3. Cách làm

- Chia dữ liệu: [điền: tỷ lệ, seed, lúc nào mở test set]
- Thước đo: [điền]
- Mô hình mốc: Dummy và Azzouz (1976)
- Mô hình học máy: [điền: các mô hình, cách chọn tham số]

## 4. Kết quả

### 4.1. So mô hình bằng cross-validation

[điền: bảng từ `reports/so_sanh_mo_hinh_A.csv`, kèm 2 câu nhận xét]

### 4.2. Kết quả trên test set

[điền: MAE, RMSE, R² từ `reports/ket_qua_A.json`, kèm khoảng tin cậy 95% và chênh lệch so với Azzouz]

### 4.3. Khoảng dự báo

[điền: độ phủ chung và độ phủ theo nhóm e]

### 4.4. Ngoài vùng học

[điền: bảng từ `reports/ngoai_suy_A.csv` và hình `t10_ngoai_suy.png`]

### 4.5. Chia theo site và sét Phần Lan

[điền: kết quả tuần 8, nếu đã có dữ liệu]

## 5. Mô hình dựa vào đâu

[điền: biến quan trọng, hình partial dependence, có hợp cơ học đất không]

## 6. Giới hạn

- Test set không hoàn toàn mù: tác giả đã nhìn toàn bộ dữ liệu lúc khám phá ở tuần 2.
- Dataset A không ghi mẫu thuộc công trường nào, nên không kiểm tra được khả năng dùng cho công trường mới.
- [điền: giới hạn khác]

## 7. Kết luận

[điền: trả lời thẳng câu hỏi ở mục 1, và khi nào thì không nên dùng mô hình này]

## Chạy lại

```bash
uv sync
uv run jupyter execute notebooks/07_boosting_va_so_mo_hinh.ipynb
```

## Tài liệu tham khảo

- Azzouz, A. S., Krizek, R. J., Corotis, R. B. (1976). Regression analysis of soil compressibility. *Soils and Foundations*, 16(2), 19-29.
- [điền: nguồn Dataset A và các bài khác đã dùng]
