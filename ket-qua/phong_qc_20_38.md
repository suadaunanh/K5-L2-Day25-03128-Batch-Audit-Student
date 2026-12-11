# Phong (P2) · QC #20–38 trên bản sau sửa

Tôi mở 19 box #20–38 trên CVAT local: lo3 task **56/job 66**, lo4 task **57/job 67**. Mỗi box được đối chiếu frame, `pp_id`, class với `lo3_fixed.json` hoặc `lo4_fixed.json`; xem cuboid trong CVAT và ảnh camera tại vị trí chiếu theo `calib.json`. Biểu đồ LiDAR cục bộ dùng để kiểm thêm điểm trong hộp và đáy. Ảnh chụp chỉ lưu ở `local/`, không đưa vào file nộp. QC không trừ ngân sách audit 40 lượt.

Đã ghi **18/19** dòng vào `qc.csv` với `reviewer=P2`: **5 OK, 10 E6, 2 E4, 1 E3**. Lo3 đã chấm 10/11; lo4 8/8. Các lỗi E6 ở cả hai lô nhiều hơn dự kiến từ báo cáo sau sửa; đây là kết quả mẫu QC, chưa tự động suy ra lỗi cả lô hay đổi phán quyết.

| # | Box | Kết quả | Bằng chứng chính |
|---|---|---|---|
| 20 | lo3 `s01f33:p7`, pp_id 4 | E6 · chinh | Car box trên bốt và bồn cây ở cam07, không có ô tô. |
| 21 | lo3 `s01f33:p12`, pp_id 820 | **Chưa chấm** | Đã mở lại task 56/job 66. Cam09 bị ô tô trắng gần hơn che gần hết vùng chiếu của box cách khoảng 46 m; 40 điểm LiDAR trong hộp chưa đủ để xác định thân xe, đáy hay kích thước. Giữ trống mã QC, ghi lý do vào `qc.csv`. |
| 22 | lo3 `s03f14:p8`, pp_id 892 | OK | Cyclist nằm trong hộp; hướng sau sửa chỉ về phía đầu xe trên cam03. |
| 23–26 | lo3 `s03f45:p7,p11,p16,p18` | E6 · chinh | Hộp Car nằm trên bụi cây, hàng rào cây hoặc mặt đường trống; không có ô tô trong hộp ở các camera phù hợp. |
| 27 | lo3 `s05f12:p14`, pp_id 898 | OK | Ô tô xa nằm trong hộp ở cam05/cam09; 52 điểm trong hộp. |
| 28 | lo3 `s05f12:p16`, pp_id 187 | E3 · chinh | Hộp Car chỉ phủ phần giữa thân van trên cam08; kích thước thiếu rõ so với xe. |
| 29–30 | lo3 `s05f24:p6,p18` | E4 · chinh | Hộp gắn Car nhưng ôm người và xe hai bánh trên cam08. |
| 31 | lo4 `s02f06:p23`, pp_id 988 | OK | Ô tô trắng nằm trong hộp ở cam08; 110 điểm trong hộp. |
| 32–33 | lo4 `s02f06:p25`, `s02f27:p23` | E6 · chinh | Một hộp phủ người/bốt bên đường, hộp còn lại phủ vỉa hè và cây; không có ô tô. |
| 34–36 | lo4 `s03f52:p17`, `s04f07:p11,p26` | E6 · chinh | Hộp Cyclist phủ cây hoặc lan can, không thấy người đi xe đạp. #36 trước đó nghi E2 theo số đo, nhưng xem camera cho thấy điểm trong hộp là lan can nên ghi E6. |
| 37–38 | lo4 `s04f27:p12,p15` | OK | Ô tô bạc và đen nằm trong hộp, LiDAR có 154 và 140 điểm. |

Các mã trên là nhận xét QC trên **file sau sửa**, không phải đánh giá lại pre-label gốc. #21 đã được mở lại nhưng vẫn không đủ căn cứ để gán `OK` hay mã E; cần góc nhìn không bị che nếu muốn chấm dứt điểm. Mẫu lo3 chỉ có một Cyclist (#22); tôi đã mở thêm Cyclist `s05f24:p9`, pp_id 483, ngoài mẫu QC và ghi một lượt audit vòng 3. Trên cam08, mũi xe hướng trái nhưng hướng hộp sau xoay π chỉ phải: E1 riêng tại box này, cần Hân xem lại tác động tới phép sửa lo3. Kết quả này không tự thay đổi phán quyết của nhóm trong `decision.md`.
