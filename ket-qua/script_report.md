# Báo cáo script kiểm tự động (`checks.py`)

## 1. Mục đích & phạm vi áp dụng
- **Tệp script kiểm tự động:** `ket-qua/checks.py`
- **Đầu vào & đầu ra:**
  - **Đầu vào:** Tệp snapshot cuboid 3D (`frame,id,class,x,y,z,l,w,h,yaw,occluded`), thư mục đám mây điểm LiDAR VF (`--data-vf`, đọc tệp `.bin` theo định dạng `sequence_<seq>/lidar/*.bin`), và tùy chọn nhật ký kiểm (`--audit`) để đối chiếu nhanh trên một snapshot chưa sửa.
  - **Đầu ra:** Danh sách cờ kiểm tra theo định dạng CSV (`frame,box_id,ma_loi,luat`) qua `--out` hoặc `stdout`, kèm thống kê JSON (`cuboid`, `co`, và `khop`, `audit_so_duoc`, `recall`, `precision` nếu có `--audit`) qua `stderr`.
- **Phạm vi kiểm tra:** Script kiểm tra tính hợp lệ dữ liệu (trùng `(frame, id)`, giá trị hữu hạn, kích thước dương, `occluded` thuộc `{0, 1}`, lớp thuộc `Car, Truck, Bus, Cyclist, Pedestrian`) và chỉ áp dụng bộ luật hình học lên các cuboid nằm trong bán kính `hypot(x, y) <= 50 m`.

## 2. Các luật kiểm tra & ngưỡng trong `checks.py`
Script tự động nạp toàn bộ hàm có tiền tố `rule_*` và gán nhãn luật theo dạng `R_<TÊN_HÀM_IN_HOA>`:

| Tên luật (`luat`) | Hàm nguồn | Mã lỗi (`ma_loi`) | Điều kiện & ngưỡng kích hoạt cờ | Ý nghĩa kiểm tra |
| --- | --- | --- | --- | --- |
| `R_DAY` | `rule_day` | `E2` | Ước lượng mặt đất `ground_z` quanh hộp (vùng mở rộng `l/2 + 4 m`, `w/2 + 4 m` ngoài đáy hộp, lấy phân vị thứ 5 của `z`, yêu cầu tối thiểu `12` điểm mặt đất và tối thiểu `12` điểm trong dải `[ground - 0.1, ground + 0.15] m`). Gắn cờ khi `abs((z - h/2) - ground) > 0.3 m`. | Phát hiện hộp lơ lửng khỏi mặt đường hoặc cắm sâu xuống nền. |
| `R_SIZE` | `rule_size` | `E3` | So sánh `(l, w, h)` với dải chuẩn `SIZES[class]` sau khi nới biên **±15%** (`low * 0.85` đến `high * 1.15`). Gắn cờ nếu bất kỳ trục nào nằm ngoài khoảng cho phép. | Phát hiện hộp có kích thước bất thường (quá nhỏ hoặc quá lớn) so với chuẩn từng loại đối tượng. |
| `R_PTS` | `rule_pts` | `E6` | Đếm số điểm LiDAR nằm bên trong cuboid (`points_in_box`). Gắn cờ khi số điểm `< 5`. | Cảnh báo hộp quá thưa điểm để kiểm tra mức độ tin cậy của nhãn (kể cả ca bị che khuất). |
| `R_OVERLAP` | `rule_overlap` | `E6` | Tìm các hộp lân cận trong bán kính `hypot(l, w) * 0.5 + 10.0 m`, tính diện tích giao trên hợp trên mặt phẳng BEV (`_bev_iou`). Gắn cờ khi `BEV IoU > 0.3`. | Phát hiện hai cuboid chồng lấn bất thường trên mặt bằng BEV (gán trùng hoặc hộp đè nhau). |
| `R_GROUND_CLIP` | `rule_ground_clip` | `E2` | Dùng cùng ước lượng `ground_z`, kiểm tra riêng trường hợp đáy hộp thấp hơn mặt đất quá ngưỡng: `(ground - (z - h/2)) > 0.3 m`. | Bắt riêng lỗi đáy cuboid bị lún/cắt sâu xuống dưới mặt đường. |
| `R_OCC_PTS` | `rule_occ_pts` | `E8` | Kiểm tra tổ hợp thuộc tính che khuất và mật độ điểm: gắn cờ khi `occluded == 0` (không bị che khuất) nhưng `len(points_in_box) < 5`. | Phát hiện sai lệch thuộc tính `occluded` hoặc hộp đặt sai vị trí trống điểm dù gắn nhãn không che khuất. |

### Bảng dải kích thước chuẩn `SIZES` và biên ±15% trong `R_SIZE`
- **Car:** chuẩn `l: 3.8–5.3 m`, `w: 1.7–2.1 m`, `h: 1.4–2.1 m` (biên ±15%: `l: 3.23–6.095 m`, `w: 1.445–2.415 m`, `h: 1.19–2.415 m`).
- **Truck:** chuẩn `l: 2.0–16.0 m`, `w: 1.5–2.6 m`, `h: 0.8–4.1 m` (biên ±15%: `l: 1.70–18.40 m`, `w: 1.275–2.99 m`, `h: 0.68–4.715 m`).
- **Bus:** chuẩn `l: 10.0–18.5 m`, `w: 2.5–3.1 m`, `h: 3.0–3.5 m` (biên ±15%: `l: 8.50–21.275 m`, `w: 2.125–3.565 m`, `h: 2.55–4.025 m`).
- **Cyclist:** chuẩn `l: 1.6–3.5 m`, `w: 0.5–1.5 m`, `h: 1.4–2.0 m` (biên ±15%: `l: 1.36–4.025 m`, `w: 0.425–1.725 m`, `h: 1.19–2.30 m`).
- **Pedestrian:** chuẩn `l: 0.3–0.9 m`, `w: 0.3–0.9 m`, `h: 0.9–1.95 m` (biên ±15%: `l: 0.255–1.035 m`, `w: 0.255–1.035 m`, `h: 0.765–2.2425 m`).

## 3. Kết quả chạy thực tế & đối chiếu
### 3.1. Chạy kiểm tra gói `L2` — Vòng 1, lượt `K1` (`r1_L2_T.csv`)
- **Tổng số cờ tự động sinh ra:** `23` cờ trên gói `r1_L2_T.csv` (dùng làm đầu vào trực quan hóa 22 ảnh BEV bằng `scripts/bev_viz.py`).
- **Số lỗi thực tế xác nhận trong nhật ký `ket-qua/audit_log_r1.csv` (lượt `K1`, người kiểm `C`):** `2` lỗi.
- **Phân tích hiệu quả vận hành:**
  - **Điểm mạnh:** Script khoanh vùng nhanh các hộp nghi vấn về cao độ đáy (`E2`), kích thước biên (`E3`), mật độ điểm thấp (`E6`/`E8`) hoặc chồng lấn BEV (`E6`), giúp người kiểm tập trung vào đúng các frame có cờ thay vì dò thủ công toàn bộ từ đầu.
  - **Cờ nhiễu (`False Positive`):** Phần lớn trong `23` cờ phát sinh từ các ca biên hợp lệ (ví dụ vật thể ở xa gần mốc 50 m có `< 5` điểm nhưng vẫn xác nhận được qua camera và quỹ đạo liên frame, hoặc địa hình dốc cục bộ làm lệch `ground_z` quá `0.3 m`). Các ca này được loại bỏ sau khi đối chiếu ảnh BEV và camera trên CVAT.
  - **Giới hạn phạm vi luật (`False Negative`):** `checks.py` hiện chưa có luật tự động cho lỗi ngược hướng đầu (`E1`), bỏ sót vật thể (`E5`), hay lệch tâm (`E7`), do đó vẫn bắt buộc kết hợp kiểm tra trực quan bằng camera/BEV và đánh giá chéo qua `scripts/script_eval.py` trên các snapshot tiền sửa lỗi (`r<round>_L<n>_T.csv` và `r<round>_L<n>_K1.csv`).

### 3.2. Đánh giá định lượng toàn chuỗi (`scripts/script_eval.py`)
Số đo dưới đây chạy trên Vòng 1 với `Data-VF` tại `C:\Users\binhy\Downloads\Data-VF`, đo trên 8 snapshot tiền sửa (`r1_L1..L4_T.csv` và `r1_L1..L4_K1.csv`) đối chiếu `audit_log_r1.csv` và `schedule.csv`:

| Chỉ số | Giá trị |
| --- | --- |
| Audit đo được (lượt 2 + lượt 3) | 30 |
| Cờ do `checks.py` sinh ra | 146 |
| Cờ khớp audit | 18 |
| Recall | 0,600 |
| Precision tối thiểu | 0,123 |
| Audit nằm ngoài mẫu | `E5`: 61, `E3`: 6 |

Theo mã lỗi:

| Mã | Audit | Cờ | Khớp | Recall | Precision tối thiểu |
| --- | ---: | ---: | ---: | ---: | ---: |
| `E2` | 17 | 122 | 17 | 1,000 | 0,139 |
| `E3` | 2 | 24 | 1 | 0,500 | 0,042 |
| `E1` | 1 | 0 | 0 | 0,000 | — |
| `E4` | 5 | 0 | 0 | 0,000 | — |
| `E6` | 3 | 0 | 0 | 0,000 | — |
| `E8` | 2 | 0 | 0 | 0,000 | — |

Theo luật: `R_DAY` 122 cờ, 17 khớp (precision tối thiểu 0,139); `R_GROUND_CLIP` 10 cờ, 4 khớp (0,400); `R_SIZE` 24 cờ, 1 khớp (0,042).

Nhận xét: `E2` là mã duy nhất đạt recall 1,0, tức `R_DAY` bắt đủ các ca đáy lệch đã ghi audit. Precision thấp vì nhiều cờ `R_DAY` là ca biên (lệch 0,30–0,55 m) chưa được người kiểm xác nhận. `E1`, `E4`, `E6`, `E8` có 11 mục trong audit nhưng script không sinh cờ nào, vì `checks.py` chưa có luật cho hướng đầu (`E1`), phân loại Car/Truck (`E4`) và chỉ bắt được một phần ca hộp ma (`E6`). `E5` (61 mục) không thể đo bằng script vì là lỗi thiếu hộp, không có ID để so.

Chưa có số đo Vòng 2 vì `audit_log_r2.csv` và các snapshot `r2_*` chưa tồn tại.

## 4. Hướng cải thiện `checks.py`
1. **Tránh trùng lặp cờ `E2` giữa `R_DAY` và `R_GROUND_CLIP`:** Hiện tại khi một hộp cắm sâu xuống nền `(ground - bottom) > 0.3 m`, cả `rule_day` (`abs(bottom - ground) > 0.3`) và `rule_ground_clip` đều cùng phát cờ `E2` cho một cuboid; nên tách rõ `rule_day` chỉ bắt hộp lơ lửng `(bottom - ground) > 0.3` để tránh đếm trùng cờ.
2. **Giảm cờ nhiễu ở vùng xa trong `R_PTS` và `R_OCC_PTS`:** Điều chỉnh ngưỡng số điểm tối thiểu (`< 5`) theo khoảng cách `hypot(x, y)` (ví dụ giữ ngưỡng 5 điểm trong phạm vi `< 30 m` và hạ ngưỡng ở vùng `30–50 m`) để giảm cảnh báo giả cho các phương tiện/người ở xa.
3. **Bổ sung kiểm tra hướng di chuyển (`E1`):** Với các đối tượng có vận tốc giữa hai frame liên tiếp đủ lớn, có thể đối chiếu góc `yaw` của cuboid với vector dịch chuyển `(dx, dy)` để cảnh báo sớm lỗi quay ngược đầu xe.