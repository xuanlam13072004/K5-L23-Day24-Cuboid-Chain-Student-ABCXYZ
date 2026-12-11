# Phiên thực hành Day 24

- Mã nhóm: `NHOM` (điền mã thật khi xác nhận).
- Thành viên: A phụ trách guideline, B phụ trách audit, C phụ trách script và điều phối, D phụ trách QA. Xem [TEAM.md](TEAM.md).
- Nguồn frame: L1 dùng sáu frame đã gán nhãn trong tập B của Day 14. L2, L3 và L4 dùng các chỉ số `f15` đến `f20` từ sequence `02`, `03` và `04` tương ứng. Nhóm chọn theo danh sách cố định nên SEED chọn frame để trống.
- SHA256 danh sách frame: `d27ca6a9a4fba605faa52fe170d22c9a5cafb30df3c8efeee767ab5302c0543b`.
- Nguồn nhãn L1: `pred_B.json` của Day 14 chứa 66 hộp PointPillars trên sáu frame đã chọn, dùng để xuất `r0_L1.csv`. `ref_B.json` chứa 75 hộp đã sửa, gồm hai hộp có cờ che khuất, dùng làm bản nhãn để A soát theo guideline v0 trước khi xuất snapshot lượt tác giả.

| Phần | Frame | Tác giả | K1 vòng 1 | K2 vòng 1 | K1 vòng 2 | K2 vòng 2 | Task ID CVAT |
| --- | --- | --- | --- | --- | --- | --- | --- |
| L1 | `s01f35`, `s02f00`, `s02f37`, `s03f21`, `s03f57`, `s04f28` | A | B | C | C | B | 31 |
| L2 | `s02f15`–`s02f20` | B | C | D | D | C | Điền khi tạo task |
| L3 | `s03f15`–`s03f20` | C | D | A | A | D | Điền khi tạo task |
| L4 | `s04f15`–`s04f20` | D | A | B | B | A | Điền khi tạo task |

Vòng 2 giữ nguyên tác giả và frame, đổi chỗ K1 và K2. Các mã frame theo thứ tự có trong [lịch vòng 1](schedule.csv) và [lịch vòng 2](schedule_r2.csv).
