# Phiên thực hành Day 24

- Mã nhóm: `ABCXYZ`.
- Thành viên: A phụ trách guideline, B phụ trách audit, C phụ trách script và điều phối, D phụ trách QA. Xem [TEAM.md](TEAM.md).
- Nguồn frame: L1 dùng sáu frame đã gán nhãn trong tập B của Day 14. L2, L3 và L4 dùng các chỉ số `f15` đến `f20` từ sequence `02`, `03` và `04` tương ứng. Nhóm chọn theo danh sách cố định nên SEED chọn frame để trống.
- SHA256 danh sách frame: `d27ca6a9a4fba605faa52fe170d22c9a5cafb30df3c8efeee767ab5302c0543b`.
- Nguồn nhãn L1: `pred_B.json` của Day 14 chứa 66 hộp PointPillars trên sáu frame đã chọn, dùng để xuất `r0_L1.csv`. `ref_B.json` chứa 75 hộp đã sửa, gồm hai hộp có cờ che khuất, dùng làm bản nhãn để A soát theo guideline v0 trước khi xuất snapshot lượt tác giả.

| Phần | Frame | Tác giả | K1 vòng 1 | K2 vòng 1 | K1 vòng 2 | K2 vòng 2 | Task ID CVAT |
| --- | --- | --- | --- | --- | --- | --- | --- |
| L1 | `s01f35`, `s02f00`, `s02f37`, `s03f21`, `s03f57`, `s04f28` | A | B | C | C | B | 31 |
| L2 | `s02f15`–`s02f20` | B | C | D | D | C | Điền khi tạo task |
| L3 | `s03f15`–`s03f20` | C | D | A | A | D | Điền khi tạo task |
| L4 | `s04f15`–`s04f20` | D | A | B | B | A | 65 |

Vòng 2 giữ nguyên tác giả và frame, đổi chỗ K1 và K2. Các mã frame theo thứ tự có trong [lịch vòng 1](schedule.csv) và [lịch vòng 2](schedule_r2.csv).

## Mốc T1–T2 (ghi của B)

| Mốc | Trạng thái | Ghi chú |
| --- | --- | --- |
| Task CVAT L2 | **ID 29** (http://localhost:8080/tasks/29) | người tạo: binhybc0 |
| `snapshots\r0_L2.csv` | đã có | 173 hộp pre-label |
| `snapshots\r1_L2_T.csv` | đã có (xuất từ task 29) | 104 hộp — lượt 1, bản của T (B) |
| `guideline_v0.md` | có trên remote | xem `guideline_v1.md` cho vòng 2 |

### Kiểm chéo L1 · K1

| Trường | Giá trị |
| --- | --- |
| Task CVAT | **#62** — `D14-DAY24-ABCXYZ-L1-K1-B` · http://localhost:8080/tasks/62 |
| Phần việc / lượt | L1 · K1 (người kiểm 1 của B; tác giả L1 là A) |
| Frame của L1 | s01f35 s02f00 s02f37 s03f21 s03f57 s04f28 |
| Snapshot nguồn để kiểm | `snapshots\r1_L1_T.csv` (75 hộp) |
| Snapshot xuất sau khi kiểm | `snapshots\r1_L1_K1.csv` — **đã có** (79 cuboid, 6 frame) |
| Diff T → K1 | 14 hộp sửa, 10 hộp thêm, 6 hộp xóa |
| Nhật ký | `audit_log_r1.csv` — 26 dòng cho L1 (E2 ×8, E5 ×9, E6 ×3, E3 ×2, E8 ×2, E1 ×1, E4 ×1) |
| Trạng thái | **hoàn thành** lượt K1 — snapshot hợp lệ, không còn hộp ngoài 50 m; đã push commit `ea0cc80` (rebase thành `19b4c90`) |

## Hai đầu việc tiếp theo của B

| Đầu việc | Vai | Frame | Tệp nguồn | Tệp sẽ xuất | Task CVAT |
| --- | --- | --- | --- | --- | --- |
| L4 · Vòng 1 | K2 (B kiểm chốt sau A và K1) | s04f15 s04f16 s04f17 s04f18 s04f19 s04f20 | `r1_L4_K1.csv` | `r1_L4_K2.csv` | **#65 — xong** |
| L2 · Vòng 2 | T (B là tác giả, giữ nguyên frame) | s02f15 s02f16 s02f17 s02f18 s02f19 s02f20 | `r1_L2_K2.csv` | `r2_L2_T.csv` | **#3 — xong** |

Trạng thái dữ liệu (cập nhật ngày 14/12, sau khi chốt `r1_L2_K2.csv`):

| Hạng mục | Trạng thái |
| --- | --- |
| `r1_L4_K1.csv` (68 hộp) | **đã có** trên `origin/main` (commit `28b5e97`) |
| `r1_L4_K2.csv` (119 hộp) | **đã có** trên `origin/main` (commit `28b5e97`) |
| `r1_L3_K2.csv` (135 hộp) | **đã có** trên `origin/main` (commit `1065c86`) |
| `audit_log_r1.csv` | **đã có 128 dòng**: L1 lượt 2 (B, 26 dòng), L3 lượt 3 (A, 8 dòng), L4 lượt 2 (A, 6 dòng), L4 lượt 3 (B, 57 dòng), L2 lượt 3 (31 dòng, thêm ngày 14/12). |
| `r1_L1_K2.csv` | **đã có** (79 hộp) — người kiểm K2 vòng 1 của L1 là **C** |
| `r1_L2_K2.csv` | **đã có** (105 hộp, 6 frame `s02f15`–`s02f20`) — người kiểm K2 vòng 1 của L2 là **D**, B hỗ trợ kiểm chốt thay. Bản D đẩy trước (`b280287`) nhầm frame L4, trùng byte `r1_L4_T.csv`, đã được ghi đè. |
| `r2_L2_T.csv` | **đã có** (105 hộp) — xuất từ task #3 rồi tinh chỉnh ngoài CVAT ngày 15/12: hạ đáy 8 hộp `R_DAY` chạm mặt đất LiDAR (giữ `h`), còn **2 cờ** (`s02f19 / 191`: `R_DAY` + `R_GROUND_CLIP`, giữ nguyên vì mặt đất ước lượng `+1,828 m` bất thường). Đạt mục tiêu ≤ 8 cờ. |
| `r1_L3_K1.csv` | có tệp nhưng **trùng byte** với `r1_L3_T.csv`, chưa chứng minh được lượt K1 thật của L3 |
| `r1_L4.csv` | đã xóa ngày 13/12 vì là bản trùng byte của `r1_L4_T.csv` và ngoài danh sách 28 tệp của `labkit` |
| `guideline_v1.md`, `checks.py` | đã có trong repo sau khi pull |

> Vòng 1 đã đủ 12/12 snapshot: `python -m labkit --checkpoint round-1` PASS ngày 14/12.

### Trạng thái hồ sơ theo `labkit` (cập nhật 14/12)

Chạy `python -m labkit --checkpoint round-1|qc|submit` trên bản `main` hiện tại:

| Mốc | Kết quả | Còn thiếu |
| --- | --- | --- |
| `round-1` | **PASS ngày 14/12** | — |
| `qc` | chưa đạt | 12 snapshot `r2_L1..L4_{T,K1,K2}.csv`, `audit_log_r2.csv`, `qc5.csv`, `qc5-frames.csv` |
| `submit` | chưa đạt | các mục của `qc` cộng `present.pdf` và các báo cáo cuối |

`ket-qua/qc5.csv` và `ket-qua/qc5-frames.csv` hiện chỉ là khung đúng cột: 15 cuboid mẫu của L3 lấy trên `r1_L3_K2.csv` chưa phải bộ đã khóa, và 6 frame L3 ghi `chua_quet`. Điền kết quả sau khi khóa `r2_L3_K2.csv`.
> Vòng 2 của L2 theo `schedule_r2.csv`: T = B, K1 = D, K2 = C. Vòng 1 của L4: T = D, K1 = A, K2 = B.
> Ba lượt vòng 2 của B là L2·T, L4·K1 và L1·K2, lần lượt chờ `r1_L2_K2.csv` (D), `r2_L4_T.csv` (D) và `r2_L1_K1.csv` (C).

### L4 · K2 (Task #65)

| Trường | Giá trị |
| --- | --- |
| Task CVAT | **#65** · http://localhost:8080/tasks/65 |
| Phần việc / lượt | L4 · K2 (người kiểm chốt; tác giả L4 là D, K1 là A) |
| Frame | s04f15 s04f16 s04f17 s04f18 s04f19 s04f20 |
| Snapshot K1 | `snapshots\r1_L4_K1.csv` — 68 cuboid |
| Snapshot K2 | `snapshots\r1_L4_K2.csv` — **119 cuboid**, 11 cột, đủ 6 frame, 0 hộp > 50 m |
| Diff theo tâm hộp K1 → K2 | 68/68 hộp K1 khớp; **51 hộp vẽ thêm**; 6 hộp bị sửa kích thước |
| Nhật ký | `audit_log_r1.csv` — 57 dòng mới (E5 ×51, E3 ×6), `luot=3`, `nguon_loi=K1` |
| `checks.py` | `{"cuboid": 119, "co": 1}` — còn 1 cờ E3 · `R_SIZE` ở `s04f18 / 4412` (w = 1,423 m, dưới ngưỡng Car 1,445 m) |
| Trạng thái | **hoàn thành** lượt L4 · K2 (1 cờ E3 nhẹ còn lại, cần soi camera) |

### L3 · Kiểm K2 từ snapshot

- Nguồn kiểm là `snapshots/r1_L3_K1.csv` tại commit `28b5e97`, gồm 135 hộp trong phạm vi 50 m trên sáu frame `s03f15`–`s03f20`.
- Chạy `checks.py` trên LiDAR VF và gom các luật trùng cùng mã lỗi. Có **34 hộp cần đối chiếu trong CVAT**, gồm 30 cặp hộp–mã E2 và 6 cặp hộp–mã E3. Trong số đó, hai hộp có cả hai mã.
- Ca ưu tiên ở `s03f20`, hộp Cyclist `3919`. Đáy hộp cao hơn mặt nền ước lượng **0,695 m**, chiều dài **1,211 m** so với ngưỡng dưới **1,360 m** của script. Cần kiểm góc Side, Top và ảnh camera để xác nhận.
- A xác nhận D đã đồng ý chuyển lượt và chọn `r1_L3_K1.csv` trong repo làm bản bàn giao. Bản này trùng nội dung với `r1_L3_T.csv`.
- Kiểm ngoại tuyến có AI hỗ trợ trên sáu frame, dùng LiDAR, hình chiếu cuboid lên ảnh camera và các góc Side/Front. Sửa **8 lỗi trên 6 hộp**. Đổi 4 hộp `Car` thành `Truck` sau khi xác nhận thùng hàng hở và căn lại đáy 4 hộp theo dải điểm nền, giữ đỉnh hộp.
- [Snapshot K2 của L3](snapshots/r1_L3_K2.csv) có đúng 135 hộp trên sáu frame với ID gốc. [Audit vòng 1](audit_log_r1.csv) có tám dòng L3, lượt 3. Chạy lại `checks.py` cho kết quả **32 cờ**, so với **37 cờ** trên bản nguồn. Các cờ còn lại cần xác minh thêm. Nhóm cần đồng bộ bản rà ngoại tuyến với task CVAT trên máy C trước khi dùng trong phiên kiểm trực tiếp.
