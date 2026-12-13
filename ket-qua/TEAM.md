# TEAM · Day 24

- Mã nhóm: `ABCXYZ`.
- Lớp: L2B
- Bí danh A, B, C, D. Cả nhóm thống nhất người tương ứng trước khi tạo lịch chính thức.

| Bí danh | Tên người | MSSV |
| --- | --- | --- |
| A | Nguyễn Xuân Lam | 2A202604051 |
| B | Nguyễn Bình Anh | 2A202604063 |
| C | Lê Quang Vinh | 2A202604059 |
| D | Nguyễn Tuấn Minh | 2A202603349 |

## Lịch chuyền hai vòng

| Phần việc | T và máy giữ task | K1 vòng 1 | K2 vòng 1 | K1 vòng 2 | K2 vòng 2 | Người kiểm QC5 | Tên người (T, K1, K2 r1, K2 r2) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| L1 | A | B | C | C | B | D | Nguyễn Xuân Lam, Nguyễn Bình Anh, Lê Quang Vinh, Nguyễn Bình Anh |
| L2 | B | C | D | D | C | A | Nguyễn Bình Anh, Lê Quang Vinh, Nguyễn Tuấn Minh, Lê Quang Vinh |
| L3 | C | D | A | A | D | B | Lê Quang Vinh, Nguyễn Tuấn Minh, Nguyễn Xuân Lam, Nguyễn Tuấn Minh |
| L4 | D | A | B | B | A | C | Nguyễn Tuấn Minh, Nguyễn Xuân Lam, Nguyễn Bình Anh, Nguyễn Xuân Lam |

Mỗi phần việc có 6 frame trong [lịch vòng 1](schedule.csv) và dùng lại các frame đó trong [lịch vòng 2](schedule_r2.csv). Nguồn danh sách và SHA256 được ghi trong [session.md](session.md). Người kiểm sang máy tác giả ở lượt của mình. Tại QC5, người kiểm của mỗi phần việc là thành viên chưa gán hay kiểm phần việc đó trong hai vòng.

| Người | Tên người | Vòng 1 theo thứ tự T → K1 → K2 | Vòng 2 theo thứ tự T → K1 → K2 |
| --- | --- | --- | --- |
| A | Nguyễn Xuân Lam | L1 → L4 → L3 | L1 → L3 → L4 |
| B | Nguyễn Bình Anh | L2 → L1 → L4 | L2 → L4 → L1 |
| C | Lê Quang Vinh | L3 → L2 → L1 | L3 → L1 → L2 |
| D | Nguyễn Tuấn Minh | L4 → L3 → L2 | L4 → L2 → L3 |

## Trách nhiệm và đầu ra

| Người | Việc phụ trách | Đầu ra |
| --- | --- | --- |
| **A · Guideline** | Dẫn nhóm thử 2 frame và chốt mã lỗi E1–E8. Viết guideline v0 tối đa một trang với ít nhất 5 Rule ID đo được. Gom ít nhất 3 đề xuất có bằng chứng, trình Coach duyệt và ghi mã đề xuất vào changelog v1. Kiểm QC5 phần L2. | `guideline_v0.md`, `cr_form.csv`, `guideline_v1.md`, slide 2 về lịch và phân vai |
| **B · Audit và snapshot** | Ghi SEED, SHA256, task ID và lịch. Kiểm tên và phiên bản của 28 snapshot. Gom audit hai vòng, đối chiếu frame và ID với snapshot đầu vào của người kiểm. Chạy `audit_report.py`. Gom mục tiêu cá nhân trước vòng 2 và số đo sau vòng 2. Kiểm QC5 phần L3. | `session.md`, hai lịch, hai audit log, `member_report_v0.md`, `member_report_v1.md`, slide 3 về cải thiện |
| **C · Script và điều phối** | Điều phối đồng hồ, nhắc mốc lưu và xuất. Chia cho A, B, D mỗi người đề xuất một luật dựa trên audit, sau đó cùng tích hợp ít nhất 3 luật mới vào starter. Chạy `script_eval.py` hai vòng, xem lại cờ chưa khớp và điều phối cổng QC vòng 2. Kiểm QC5 phần L4. | `checks.py`, `script_report.md`, slide 4 về luật và precision/recall |
| **D · QA và bàn giao** | Chốt trước danh sách frame quét và cách lấy mẫu theo hạn ngạch. Khóa bộ K2 vòng 2, giao mỗi người kiểm một phần việc, tổng hợp hai bảng QC5 và ký quyết định. Ghi số liệu Gold từ Coach. Gom và soát PDF 5 slide. Kiểm QC5 phần L1. | `qc5.csv`, `qc5-frames.csv`, `decision.md` hoặc `qc5.pdf`, `gold_report.md`, slide 5 và `present.pdf` |

Cả bốn người chuẩn bị task và xuất `r0` cho phần mình, làm đủ ba lượt mỗi vòng, ghi audit khi phát hiện lỗi, chốt một chỉ số cá nhân có mục tiêu trước vòng 2 và làm exit ticket. A và B làm slide 1 từ phép đo chi phí sửa pre-label trên một phần việc thực tế.

## Mốc bàn giao

| Hạn | Ai chốt | Điều kiện |
| --- | --- | --- |
| 14:45 | A + B | Guideline v0, lịch, 4 task đúng 6 frame, đủ 4 snapshot `r0`. |
| 15:30 | B | Đủ 12 snapshot vòng 1 và audit. Lượt 2 dùng ID trên bản T, lượt 3 dùng ID trên bản K1. |
| 16:30 | A + C | Guideline v1 theo duyệt của Coach, lịch vòng 2, đủ 6 luật và mục tiêu của cả 4 người. |
| 17:10 | B + C | Đủ 12 snapshot vòng 2, audit vòng 2 và ghi nhận số cờ đã xử lý hoặc lý do giữ. |
| 17:20 | D | Hai bảng QC khớp bộ K2 đã khóa. Nhắm 15 hộp/người, tổng ít nhất 60 hộp và ít nhất 10 mỗi phần việc. Trong mẫu có ít nhất 6 hộp ở frame khó, ít nhất 1 Truck hoặc Bus nếu có và hộp ở dải trên 30 đến 50 m nếu có trong phạm vi. Mỗi người quét ít nhất một frame của phần được giao. |
| 18:00 | D + cả nhóm | Báo cáo Gold, PDF đủ 5 slide, hồ sơ qua checkpoint và exit ticket từng người. |

Cuối mỗi lượt, lưu CVAT, xuất snapshot theo vai và báo đã xong cho B. Trong vòng 2, xuất bản kiểm tạm ra `local/`, chạy script rồi xử lý cờ hoặc ghi lý do giữ lại. Sau khi chốt, xuất snapshot chính thức của lượt vào `ket-qua/snapshots/` với đúng tên. Lệnh xuất cần tên tệp mới cho mỗi bản kiểm.
