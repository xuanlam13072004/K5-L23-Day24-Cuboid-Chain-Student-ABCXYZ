# Phiếu tự kiểm cá nhân · Day 24

Đọc [bài bằng ảnh](../docs/lab/nhap-mon-day-24.html). Tự trả lời rồi mới mở gợi ý. Có thể ghi trên giấy hoặc lưu phiếu PDF trực tiếp từ bài bằng ảnh.

| Ca | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Việc cần kiểm thêm hoặc hành động kế tiếp |
| --- | --- | --- | --- |
| Ảnh bãi xe · Hướng đầu | Quay lại hướng đầu hộp cho đúng phía đầu xe (E1); giữ nguyên tâm và kích thước nếu đang khớp | Mũi tên chỉ về phía cụm đèn hậu màu đỏ (phần đuôi xe) thay vì hướng đầu xe | Xác nhận lại hướng đầu vật thể bằng ảnh camera trước khi lưu trên CVAT |
| Sơ đồ · Đáy hộp | Hạ cả hộp xuống để đáy chạm mặt đường (E2) | Đáy hộp lơ lửng tạo khe hở so với đường ngang mặt đường, trong khi chiều cao tổng thể vẫn giữ nguyên | Trên CVAT, kiểm tra mặt nền bằng góc nhìn bên và cụm điểm (LiDAR) trước khi lưu; tránh kéo riêng cạnh đáy làm tăng chiều cao hộp |
| Sơ đồ · Kích thước và tâm | Hộp quá nhỏ: nới các cạnh bị thiếu (E3). Hộp lệch tâm: dời nguyên hộp về tâm vật (E7) | Hộp giữa trùng tâm nhưng cắt vào thân xe; hộp phải giữ kích thước nhưng trượt khỏi thân xe | Dùng thêm góc nhìn khác hoặc cụm điểm để kiểm phần vật thể bị xe khác che khuất |
| Ảnh Hội An | Người đi bộ (*Pedestrian*) | Người áo tím đứng cạnh xe đạp chở hàng, chân chạm mặt đường và tay giữ tay lái (chưa ngồi lái xe hai bánh) | Nếu chân hoặc tư thế bị che và thiếu bằng chứng rõ ràng, chuyển sang chờ kiểm thêm; nếu muốn xem thêm góc ảnh thì chọn góc nhìn ngang/trước hoặc cụm điểm quanh chân và tay lái để xác nhận đang dắt hay đang lái |
| Lô A | Giao lô (*Release*) | Đã quét đủ frame đã chọn, tỷ lệ lỗi chính 3/60 = 5%, không phát hiện lỗi E5 và không còn ca chờ | Hoàn tất bàn giao lô A theo đúng quy trình của nhóm |
| Lô B | Sửa và kiểm lại (*Rework*) | Lượt quét xác minh có một người ở khoảng cách 22 m chưa có hộp (lỗi E5); lỗi E5 đã xác minh ở ≤ 30 m là lỗi nặng kể cả khi nằm ngoài mẫu hộp | Chuyển lô B sang sửa (gắn hộp/xử lý E5) và kiểm lại trước khi giao lô |
| Lô C | Chờ kiểm (*Hold*) | Có một vật nghi bỏ sót nhưng ảnh hiện tại chưa đủ để xác minh và chưa có căn cứ Rework khác | Ghi rõ mã frame và vị trí nghi thiếu, sau đó tìm thêm góc camera hoặc cụm điểm đủ để xác nhận vật có thuộc phạm vi gán hay không trước khi ký giao lô |

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu:
- Đổi/làm rõ: Khi hộp bị lơ lửng (E2) thì phải hạ cả hộp (không kéo riêng cạnh đáy để tránh làm sai chiều cao), và lỗi bỏ sót vật thể (E5) ở ≤ 30 m dù phát hiện ngoài mẫu hộp vẫn là lỗi nặng cần Rework.
- Còn phân vân: Ở các ca vật thể bị che khuất một phần trong cảnh thực tế, cần đối chiếu kỹ giữa góc nhìn camera và cụm điểm để phân biệt chắc chắn giữa lỗi kích thước (E3), lệch tâm (E7), hay thiếu bằng chứng cần Hold.