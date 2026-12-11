# Quyết định nghiệm thu QC 5 · Day 24

- **Quyết định lô:** **HOLD / REWORK** (Chưa đủ điều kiện Release)
- **Thời điểm lập:** 2026-12-11

## Căn cứ bằng chứng hiện có
1. **Thiếu luồng kiểm chéo & vòng 2:** Hiện có `r0_L1..L4.csv`, `r1_L1..L4_T.csv`, `r1_L1_K1.csv`, `r1_L2_K1.csv` và tệp `r1_L3_K1.csv`. Riêng `r1_L3_K1.csv` là bản sao byte-identical của `r1_L3_T.csv`, nên không được tính là bằng chứng K1 đã kiểm. Vẫn thiếu các lượt kiểm K1/K2 vòng 1 còn lại, `audit_log_r1.csv`, `audit_log_r2.csv` và bộ bản khóa vòng 2 (`r2_L*_K2.csv`) để lấy mẫu QC 5 (`qc5.csv`, `qc5-frames.csv`).
2. **Kết quả chạy sơ bộ lại:** Dùng `ket-qua/checks.py` hiện tại với Data-VF tại `C:\Users\Admin\Downloads\Data-VF` trên snapshot gần nhất còn có của từng phần: `r1_L1_K1.csv` (79 hộp) có **6 cờ**, `r1_L2_K1.csv` (104 hộp) có **23 cờ**, `r1_L3_T.csv` (135 hộp) có **37 cờ**, `r1_L4_T.csv` (68 hộp) có **10 cờ**; tổng **76 cờ**. Đây là cờ sàng lọc trên snapshot vòng 1, chưa phải kết quả QC vòng 2 hay lỗi đã xác minh. Số **85** trong ghi nhận trước không tái lập được bằng script hiện tại. Script hiện chưa có luật `R_CAR_TRUCK`, `R_ASPECT` và `R_SPARSE_UNOCCLUDED` của guideline v1, nên không thể dùng riêng kết quả này để nghiệm thu guideline v1.

## Kế hoạch QC5 đã chốt (chờ snapshot K2 vòng 2)
- Quét toàn bộ 6 frame của mỗi phần theo `schedule_r2.csv` (24 frame), thay vì chỉ lấy mức tối thiểu 1 frame/phần. Người quét: **D → L1**, **A → L2**, **B → L3**, **C → L4**.
- Lấy **15 cuboid/phần** (60 tổng), duy nhất và trong phạm vi 50 m; bốc mẫu ngẫu nhiên theo seed `20261211`. Bảo đảm có ít nhất 6 cuboid ở frame khó do Coach chỉ định, có Truck/Bus nếu xuất hiện, và có cuboid ở dải 30–50 m nếu có. Nếu các điều kiện phân tầng làm số mẫu vượt 60 thì giữ toàn bộ mẫu bổ sung.
- Chỉ điền kết quả vào hai bảng QC sau khi khóa đủ `r2_L1..L4_K2.csv`. Data-VF hỗ trợ xem LiDAR/camera nhưng không thay thế snapshot đã khóa hoặc số liệu Gold của Coach.

## Hành động yêu cầu trước khi Release
1. Hoàn tất các lượt kiểm `K1/K2` còn thiếu của vòng 1 và ghi đầy đủ `audit_log_r1.csv`.
2. Áp dụng [guideline_v1.md](guideline_v1.md) và chạy cổng QC `checks.py` ở vòng 2 cho cả 4 phần việc đến khi xuất đủ `r2_L1..L4_K2.csv`.
3. Lấy mẫu ≥ 60 cuboid vào `qc5.csv` và quét frame tìm `E5` vào `qc5-frames.csv` trước khi ký **Release**.
