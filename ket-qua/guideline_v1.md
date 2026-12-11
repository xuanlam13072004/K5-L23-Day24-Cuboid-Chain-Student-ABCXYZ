# Guideline v1 · Day 24 · Nhóm `NHOM`

**Phạm vi vòng 2.** Giữ nguyên phạm vi từ v0: gán cuboid dạng **Shape** cho từng vật trong từng frame với `√(x² + y²) ≤ 50 m`, dùng 5 lớp **Car, Truck, Bus, Pedestrian, Cyclist**. Người dắt xe là `Pedestrian`; người đang lái xe hai bánh và xe nằm trong cùng một hộp `Cyclist`.

| Rule ID | Cách kiểm và quyết định |
| --- | --- |
| `[R-NHOM-01]` · Che khuất & thưa điểm gần | Bật `occluded=1` khi có vật cản che một phần vật theo hướng nhìn LiDAR. Với vật trong `30 m` có `< 15` điểm LiDAR nhưng `occluded=0` (bị `R_SPARSE_UNOCCLUDED` gắn cờ), bắt buộc đối chiếu camera để bật `occluded=1` hoặc xóa hộp ma (**E6**). Sai thuộc tính ghi **E8 nhẹ**. |
| `[R-NHOM-02]` · Thưa điểm | Dùng **15% thể tích ước lượng** làm mốc. Từ mốc này trở lên và xác định được lớp, vị trí, biên hộp thì gán. Dưới mốc, đối chiếu camera và chỉ gán khi đủ căn cứ cho cả ba; thiếu căn cứ thì chuyển phân xử. |
| `[R-NHOM-03]` · Hướng đầu | Căn mũi tên về đầu xe bằng Top và camera; với `Pedestrian`, căn theo hướng đi hoặc hướng mặt. `≤ 30°` đạt, `> 30° đến 90°` là **E1 chính**, `> 90°` là **E1 nặng**. |
| `[R-NHOM-04]` · Đáy chạm đường & cổng QC | Dùng Side để căn đáy `z_đáy = z_tâm − h/2` chạm mặt đường; lệch `> 0,30 m` là **E2 chính**. Trước khi xuất bản chính thức vòng 2, bắt buộc chạy `ket-qua/checks.py` (`R_DAY`) để hạ/nâng cả hộp hoặc ghi rõ lý do giữ lại nếu do lề đường/dốc. |
| `[R-NHOM-05]` · Car/Truck | Bán tải thùng hở hoặc van khoang hàng là **Truck**; van khoang hành khách là **Car**. Bổ sung ngưỡng cảnh báo: mọi hộp `Car` có `l > 5,3 m` hoặc `h > 2,1 m` (`R_CAR_TRUCK`) bắt buộc mở camera kiểm lại phân loại. Sai lớp Car/Truck là **E4 chính**. |
| `[R-NHOM-06]` · Hình học hợp lệ & chống trùng | Với `Car, Truck, Bus, Cyclist`, luôn giữ `l ≥ w` (`R_ASPECT`, tránh đảo trục thành **E3**). Không để hai hộp ở cùng độ cao có tâm cách nhau `< 0,8 m` (`R_OVERLAP`, tránh trùng hộp/hộp ma **E6**). |

**Mã lỗi còn lại.** **E3 chính** khi một chiều sai `> 15%` hoặc ngoài dải tham chiếu Bảng 4.3. **E4 nặng** khi nhầm `Pedestrian` với `Cyclist`. **E5** khi thiếu hộp cho vật đủ điều kiện (`≤ 30 m` mức **nặng**, `30–50 m` mức **chính**). **E6 chính** khi xác nhận hộp ma. **E7 chính** khi tâm lệch `> 0,30 m`.

## Changelog v0 → v1

| Mã đề xuất | Mục cập nhật | Tóm tắt thay đổi và căn cứ từ vòng 1 | Trạng thái |
| --- | --- | --- | --- |
| `CR-01` | `[R-NHOM-04]` | Bắt buộc chạy `R_DAY` trước khi chuyền lượt vòng 2; vòng 1 ghi nhận `68/382` hộp bản T bị cờ `R_DAY` (`L1: 12`, `L2: 21`, `L3: 30`, `L4: 5`). | Đề xuất từ vòng 1 (chờ Coach duyệt chính thức) |
| `CR-02` | `[R-NHOM-05]` | Thêm ngưỡng cảnh báo `Car` (`l > 5,3 m` hoặc `h > 2,1 m`, `R_CAR_TRUCK`) sau khi phát hiện 5 ca vượt ngưỡng ở `L1` (`5184`), `L3` (`3800`, `3824`) và `L4` (`49`, `63`). | Đề xuất từ vòng 1 (chờ Coach duyệt chính thức) |
| `CR-03` | `[R-NHOM-01]` | Rà các ca `≤ 30 m` có `< 15` điểm nhưng `occluded=0` (`R_SPARSE_UNOCCLUDED`) dựa trên 2 ca `s03f15` (`3755`, `3909`). | Đề xuất từ vòng 1 (chờ Coach duyệt chính thức) |
| `CR-04` | `[R-NHOM-06]` | Thêm quy tắc `l ≥ w` (`R_ASPECT`, 2 ca L3: `3878`, `3919`) và chống trùng tâm `< 0,8 m` (`R_OVERLAP`, 2 cặp ở L1 `5186-5187` và L3 `3913-3914`). | Đề xuất từ vòng 1 (chờ Coach duyệt chính thức) |
