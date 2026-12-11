# Quyết định nghiệm thu QC 5 · Day 24

- **Quyết định lô:** **HOLD / REWORK** (Chưa đủ điều kiện Release)
- **Thời điểm lập:** 2026-12-11

## Căn cứ bằng chứng hiện có
1. **Thiếu luồng kiểm chéo & vòng 2:** Hiện mới có `r0_L1..L4.csv`, `r1_L1..L4_T.csv`, `r1_L1_K1.csv` và `r1_L2_K1.csv`; chưa có đủ bản `K2` vòng 1, `audit_log_r1.csv`, `audit_log_r2.csv` và bộ bản khóa vòng 2 (`r2_L*_K2.csv`) để lấy mẫu QC 5 (`qc5.csv`, `qc5-frames.csv`).
2. **Số cờ tự động còn tồn đọng trên bản mới nhất của từng phần:**
   - `r1_L1_K1.csv` (79 hộp): còn **9 cờ** (`R_DAY: 3`, `R_SIZE: 2`, `R_CAR_TRUCK: 2`, `R_OVERLAP: 2`).
   - `r1_L2_K1.csv` (104 hộp): còn **22 cờ** (`R_DAY: 21`, `R_SIZE: 1`).
   - `r1_L3_T.csv` (135 hộp): còn **44 cờ** (`R_DAY: 30`, `R_SIZE: 6`, `R_CAR_TRUCK: 2`, `R_ASPECT: 2`, `R_OVERLAP: 2`, `R_SPARSE_UNOCCLUDED: 2`).
   - `r1_L4_T.csv` (68 hộp): còn **10 cờ** (`R_DAY: 5`, `R_SIZE: 3`, `R_CAR_TRUCK: 2`).
   - Tổng cộng còn **85 cờ** chưa qua cổng QC vòng 2.

## Hành động yêu cầu trước khi Release
1. Hoàn tất các lượt kiểm `K1/K2` còn thiếu của vòng 1 và ghi đầy đủ `audit_log_r1.csv`.
2. Áp dụng [guideline_v1.md](guideline_v1.md) và chạy cổng QC `checks.py` ở vòng 2 cho cả 4 phần việc đến khi xuất đủ `r2_L1..L4_K2.csv`.
3. Lấy mẫu ≥ 60 cuboid vào `qc5.csv` và quét frame tìm `E5` vào `qc5-frames.csv` trước khi ký **Release**.
