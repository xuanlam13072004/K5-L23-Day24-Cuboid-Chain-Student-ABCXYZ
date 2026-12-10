# Guideline v0 · Day 24 · Nhóm `NHOM`

**Phạm vi vòng 1.** Gán cuboid dạng **Shape** cho từng vật trong từng frame, với khoảng cách ngang `√(x² + y²) ≤ 50 m` tính đến tâm hộp. Dùng 5 lớp **Car, Truck, Bus, Pedestrian, Cyclist**. Người dắt xe là Pedestrian. Người đang lái xe hai bánh và xe nằm trong cùng một hộp Cyclist.

| Rule ID | Cách kiểm và quyết định |
| --- | --- |
| `[R-NHOM-01]` · Che khuất | Bật `occluded=1` khi xác nhận có vật cản che một phần vật theo hướng nhìn LiDAR. Kiểm vị trí trước–sau và đối chiếu camera. Hộp bao cả phần vật suy ra được. Sai thuộc tính ghi **E8 nhẹ**. |
| `[R-NHOM-02]` · Thưa điểm | Dùng **15% thể tích ước lượng** làm mốc theo khoảng 15–20% của Day 13. Nếu thấy từ mốc này trở lên và xác định được lớp, vị trí, biên hộp thì gán. Dưới mốc, đối chiếu camera và chỉ gán khi đủ căn cứ cho cả ba. Nếu còn thiếu căn cứ, ghi ca chờ phân xử. |
| `[R-NHOM-03]` · Hướng đầu | Căn mũi tên về đầu xe bằng Top và camera. Với Pedestrian, căn theo hướng đi hoặc hướng mặt khi đứng yên. Dùng chênh góc nhỏ nhất trên vòng 360°. **≤30° đạt**, **>30° đến 90° là E1 chính**, **>90° là E1 nặng**. |
| `[R-NHOM-04]` · Đáy chạm đường | Dùng Side để so `z_đáy = z_tâm − h/2` với mặt đường ngay dưới vật. Căn đáy chạm mặt đường. Đáy nổi hoặc chìm **>0,30 m** là **E2 chính**. |
| `[R-NHOM-05]` · Car/Truck | Dùng ít nhất một dấu hiệu cấu tạo thấy rõ trên camera. Bán tải có thùng hàng hở hoặc van có khoang hàng là **Truck**. Van có khoang hành khách là **Car**. Nếu chưa xác định được công năng khoang sau, chuyển phân xử. Sai lớp Car/Truck là **E4 chính**. |

**Mã lỗi còn lại.** **E3 chính** khi một chiều sai >15% so với vật hoặc ngoài dải tham chiếu Bảng 4.3. **E4 nặng** khi nhầm Pedestrian với Cyclist, các ca sai lớp khác ghi **E4 chính**. **E5** khi thiếu hộp cho vật đủ điều kiện gán, mức **nặng** trong 30 m và **chính** ở khoảng trên 30 đến 50 m. **E6 chính** khi xác nhận hộp ma. **E7 chính** khi tâm lệch rõ khỏi cụm điểm của vật, thường >0,30 m.

**Hiệu chuẩn và audit.** A dẫn cả nhóm thử trên **2 frame có pre-label tạm** trước vòng 1. T/K1/K2 đối chiếu Top, Side, Front và camera, rồi quét frame tìm E5. K1/K2 ghi mỗi lỗi một dòng với frame, ID nếu có, mức và bằng chứng. Ca chưa rõ ghi vị trí, dấu hiệu thấy được và chuyển Coach phân xử.

[Day 24 · Mã lỗi và cách ghi audit](../docs/lab-day24.html#khuon-ma-loi) · [Day 13 · Guideline và Bảng 4.3](https://github.com/VinUni-AI20k/K5-L23-Day13-PointCloud-Cuboid-Lab/blob/main/docs/GUIDELINE.md)
