# Báo cáo thành viên · Vòng 1 (Baseline v0) · Day 24

## 1. Chi phí sửa pre-label (`r0` → `r1_*_T`)

| Phần việc | Tác giả | `r0` (hộp) | `r1_T` (hộp) | Giữ (`kept`) | Sửa (`edited`) | Xóa (`deleted`) | Thêm (`added`) | Chi phí sửa |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | A | 66 | 75 | 57 | 0 | 9 | 18 | 20,7 |
| L2 | B | 173 | 104 | 72 | 12 | 89 | 20 | 52,7 |
| L3 | C | 161 | 135 | 112 | 6 | 43 | 17 | 32,9 |
| L4 | D | 63 | 69 | 63 | 0 | 0 | 6 | 6,0 |
| **Tổng** | **Cả nhóm** | **463** | **383** | **304** | **18** | **141** | **61** | **112,3** |

## 2. Chỉ số baseline và mục tiêu cá nhân trước Vòng 2

Đơn vị đo thống nhất: **số cờ tự động từ `ket-qua/checks.py` trên 10 hộp (`≤ 50 m`)** ở bản tác giả `r1_*_T.csv`.

| Thành viên | Phần sở hữu | Số hộp (`≤ 50 m`) | Tổng cờ vòng 1 | Mật độ cờ vòng 1 (cờ / 10 hộp) | Mục tiêu vòng 2 (cờ / 10 hộp) | Hành động dự kiến |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| **A** | L1 | 75 | 17 | 2,27 | ≤ 0,80 | Hạ/nâng đáy `R_DAY` ở Side, soát cặp `5186-5187` và hộp `5184` |
| **B** | L2 | 104 | 22 | 2,12 | ≤ 0,80 | Rà soát 21 ca `R_DAY` trên `s02f15–s02f20` bằng `checks.py` |
| **C** | L3 | 135 | 44 | 3,26 | ≤ 1,20 | Sửa 30 ca `R_DAY`, 2 ca đảo trục `R_ASPECT`, bật `occluded` cho `3755/3909` |
| **D** | L4 | 68 | 10 | 1,47 | ≤ 0,60 | Soát 5 ca `R_DAY`, 3 ca `R_SIZE` và 2 ca `R_CAR_TRUCK` (`49`, `63`) |
