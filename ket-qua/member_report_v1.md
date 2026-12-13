# Báo cáo thành viên · Sau Vòng 2 (v1) · Day 24

Cập nhật ngày 13/12 sau khi pull `1065c86`. Số liệu lấy từ repo hiện tại và `ket-qua/checks.py` chạy trên LiDAR `Data-VF`.

## 1. Tiến độ thực tế

- **Đã có:** 4 snapshot `r0_L1..L4.csv`; 4 snapshot tác giả vòng 1 (`r1_L1..L4_T.csv`); `r1_L1_K1.csv`, `r1_L2_K1.csv`, `r1_L3_K2.csv`, `r1_L4_K1.csv` (68 hộp) và `r1_L4_K2.csv` (119 hộp); `audit_log_r1.csv` 97 dòng.
- **Còn thiếu để khép Vòng 1:** `r1_L1_K2.csv` (C) và `r1_L2_K2.csv` (D).
- **Cần xác minh lại:** `r1_L2_K1.csv` trùng byte với `r1_L2_T.csv`, `r1_L3_K1.csv` trùng byte với `r1_L3_T.csv`. Cả hai chưa chứng minh được lượt K1 thật.
- **Vòng 2:** chưa có snapshot nào trong 12 tệp `r2_L1..L4_{T,K1,K2}.csv`, chưa có `audit_log_r2.csv`, `qc5.csv`, `qc5-frames.csv`.
- **Ba lượt vòng 2 của B** (`schedule_r2.csv`): L2·T chờ `r1_L2_K2.csv` (D), L4·K1 chờ `r2_L4_T.csv` (D), L1·K2 chờ `r2_L1_K1.csv` (C).

## 2. Phân tích cờ của B trên L2 (vòng 1)

Chạy `checks.py` trên `r1_L2_T.csv` (bản của B; `r1_L2_K1.csv` cho kết quả y hệt vì trùng byte):

```
{"cuboid": 104, "co": 23}
```

| Luật | Mã lỗi | Số cờ | Ý nghĩa |
| --- | --- | ---: | --- |
| `R_DAY` | E2 | 21 | Đáy hộp lệch mặt đất ước lượng hơn 0,30 m |
| `R_GROUND_CLIP` | E2 | 1 | Đáy hộp thấp hơn mặt đất hơn 0,30 m (cùng hộp với `R_DAY`) |
| `R_SIZE` | E3 | 1 | Kích thước ngoài dải chuẩn lớp sau khi nới ±15% |

Tổng 22 hộp bị cờ trên 104 cuboid, mật độ **2,12 cờ/10 hộp**. Phân bố theo frame: `s02f15` 3, `s02f16` 2, `s02f17` 3, `s02f18` 5, `s02f19` 3, `s02f20` 6.

Lệch đáy của 21 hộp `R_DAY` có mặt đất ước lượng được: nhỏ nhất `+0,316 m`, trung vị `+0,381 m`, lớn nhất `+0,549 m`. Hai ca đáng chú ý:

- `s02f19 / 4160`: lệch đáy **−3,643 m** (đáy −1,814 m, mặt đất ước lượng +1,828 m). Đây là ca duy nhất bị cả `R_DAY` và `R_GROUND_CLIP`; mặt đất ước lượng dương bất thường nên cần mở Side và camera để phân biệt lỗi hộp hay lỗi ước lượng nền.
- `s02f18 / 4243` (Pedestrian): `h = 0,636 m`, dưới ngưỡng dưới `0,765 m` của dải Pedestrian ±15% → **E3**. Hộp chỉ có 10 điểm, không ước lượng được mặt đất.

Chi tiết từng hộp (tọa độ, kích thước, đáy, mặt đất, số điểm) nằm trong `local/L2_r2_checklist.md`.

## 3. Kết quả cải thiện theo mục tiêu cá nhân

| Thành viên | Phần việc | Vòng 1 (`r1_T`, cờ/10 hộp) | Đã ghi nhận thêm ở Vòng 1 (`K1`) | Vòng 2 (cờ/10 hộp) | Mục tiêu | Mức đạt |
| --- | --- | ---: | --- | ---: | ---: | ---: |
| **A** | L1 | 2,27 (17/75) | `r1_L1_K1`: 1,14 (9/79) | Chưa có `r2_L1` | ≤ 0,80 | 0% (chờ vòng 2) |
| **B** | L2 | 2,12 (22/104) | `r1_L2_K1` trùng byte với T, không tính là lượt kiểm | Chưa có `r2_L2` | ≤ 0,80 | 0% (chờ vòng 2) |
| **C** | L3 | 3,26 (44/135) | `r1_L3_K1` trùng byte với T, không tính là lượt kiểm | Chưa có `r2_L3` | ≤ 1,20 | 0% (chờ vòng 2) |
| **D** | L4 | 1,47 (10/68) | `r1_L4_K1` (68 hộp) đã có, `r1_L4_K2` (119 hộp) đã có | Chưa có `r2_L4` | ≤ 0,60 | 0% (chờ vòng 2) |

*(Điểm cải thiện giữ ở mức `0` theo đúng quy định của `RUBRIC.md` do thiếu bộ snapshot vòng 2 để so sánh trên cùng cơ sở.)*

Số đo `scripts/script_eval.py` cho `checks.py` ở Vòng 1 (8 snapshot T/K1, `audit_log_r1.csv`): 30 mục audit đo được, 146 cờ, 18 khớp, **recall 0,600**, **precision tối thiểu 0,123**. Chi tiết theo mã lỗi nằm ở mục 3.2 của [script_report.md](script_report.md).

## 4. Mục tiêu của B khi sang Vòng 2

Mục tiêu: `r2_L2_T.csv` đạt **≤ 0,80 cờ/10 hộp** (từ 2,12), tức khoảng **≤ 8 cờ** trên 104 hộp.

| Nhóm việc | Số cờ vòng 1 | Cách xử lý ở vòng 2 |
| --- | ---: | --- |
| Hạ/nâng đáy theo `R_DAY` (E2) | 21 | Căn đáy hộp chạm mặt đường bằng góc Side, ưu tiên các hộp trong 15 m vì có nhiều điểm nhất |
| Ước lượng nền sai (`s02f19 / 4160`) | 1 | Soi riêng: nếu mặt đất thật âm như các hộp lân cận thì đây là cờ nhiễu, ghi lý do giữ |
| Kích thước Pedestrian (`s02f18 / 4243`) | 1 | Nâng `h` lên tối thiểu 0,765 m hoặc xóa hộp nếu là hộp ma (10 điểm, 35,95 m) |

Khi D đẩy `r1_L2_K2.csv`, B nạp lên CVAT, sửa theo `local/L2_r2_checklist.md` rồi xuất `r2_L2_T.csv`.
