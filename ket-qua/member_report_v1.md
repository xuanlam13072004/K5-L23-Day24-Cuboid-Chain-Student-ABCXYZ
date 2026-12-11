# Báo cáo thành viên · Sau Vòng 2 (v1) · Day 24

## 1. Tiến độ thực tế
- **Dữ liệu hiện có:** Có 4 snapshot `r0_L1..L4.csv`, 4 snapshot tác giả vòng 1 (`r1_L1..L4_T.csv`) và các tệp `r1_L1_K1.csv`, `r1_L2_K1.csv`. Tệp `r1_L3_K1.csv` cũng có trong thư mục nhưng là bản sao byte-identical của `r1_L3_T.csv`, không chứng minh đã có lượt kiểm K1.
- **Dữ liệu còn thiếu:** Các lượt kiểm K1/K2 vòng 1 chưa có bằng chứng đầy đủ (bao gồm `L1_K2`, `L2_K2`, `L3_K2`, `L4_K1/K2` và lượt K1 thực tế của L3), `audit_log_r1.csv`, `audit_log_r2.csv` và toàn bộ 12 snapshot vòng 2 (`r2_L1..L4_{T,K1,K2}.csv`) chưa được thu thập đủ.

## 2. Kết quả cải thiện theo mục tiêu cá nhân

| Thành viên | Phần việc | Vòng 1 (`r1_T`, cờ/10 hộp) | Đã ghi nhận thêm ở Vòng 1 (`K1`) | Vòng 2 (cờ/10 hộp) | Mục tiêu | Mức đạt |
| --- | --- | ---: | --- | ---: | ---: | ---: |
| **A** | L1 | 2,27 (17/75) | `r1_L1_K1`: 1,14 (9/79) | Chưa có `r2_L1` | ≤ 0,80 | 0% (chờ vòng 2) |
| **B** | L2 | 2,12 (22/104) | `r1_L2_K1`: 2,12 (22/104) | Chưa có `r2_L2` | ≤ 0,80 | 0% (chờ vòng 2) |
| **C** | L3 | 3,26 (44/135) | `r1_L3_K1` là bản sao T, không tính là lượt kiểm | Chưa có `r2_L3` | ≤ 1,20 | 0% (chờ vòng 2) |
| **D** | L4 | 1,47 (10/68) | Chưa có `r1_L4_K1` | Chưa có `r2_L4` | ≤ 0,60 | 0% (chờ vòng 2) |

*(Điểm cải thiện giữ ở mức `0` theo đúng quy định của `RUBRIC.md` do thiếu bộ snapshot vòng 2 để so sánh trên cùng cơ sở.)*
