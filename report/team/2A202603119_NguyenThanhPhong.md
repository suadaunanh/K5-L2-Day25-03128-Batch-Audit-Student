# Báo cáo cá nhân Day 25 · Nguyễn Thanh Phong

MSSV **2A202603119** · Vai **P2** · Nhóm **03128**

Tôi điền mã nhóm và cách so với năm lô còn lại vào `ket-qua/audit_plan.md`; sau khi P1 hoàn thiện script, tôi đối chiếu `batch_report.json` với dữ liệu gốc và rà ID các box trong danh sách T4. Danh sách 32 box của Hân có đúng frame, class, `pp_id`. Khi P1 đã mở và sửa lo1–lo4, tôi kiểm độc lập thêm lo3/lo4 trên các box khác. Kết quả kiểm số nằm trong `ket-qua/phong_review_lo1_lo2.md`, `phong_review_lo3_lo4.md` và `phong_review_lo6_vong3.md`.

| Phần | Kết luận hiện có | Dấu hiệu đã kiểm | Việc còn thiếu |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Chưa có kết quả | Chưa nhận frame Day 24 Coach chọn và CSV nhãn v1 | Chạy T1 khi có đúng hai đầu vào |
| Vòng 1 · lo3, lo4 | lo3 nghi `L-YAW`; lo4 nghi `L-SIZE` | lo3: 7/17 Cyclist có Car gần lệch yaw >135°; lo4: 135 Car có trung vị 3,540 × 1,486 × 1,274 m, 0% trọn Bảng 4.3 | P1 đã mở và ghi kết quả vòng 2 trong nhật ký; tôi chưa tự xác nhận các box đó trên CVAT |
| Vòng 2 · lo1, lo2 | P1 đã mở thay và ghi kết quả | `audit_log.csv`: 4 Cyclist lo1 lệch cùng hướng; lo2 có 2 vật thật và 2 lỗi lẻ khác kiểu | Tôi chưa mở các task trên máy Hân, không nhận kết quả này là quan sát của P2 |
| Kiểm độc lập lo3, lo4 | Lo3 chưa có xác nhận camera mới; lo4 có thêm bằng chứng số ủng hộ box nhỏ | Tôi xem 4 Cyclist lo3 qua ảnh camera và 3 Car lo4 qua biểu đồ LiDAR từ dữ liệu cục bộ; ở lo4, số điểm trong ba box tăng 376→751, 119→239 và 291→1114 sau scale 1,17 | Cần CVAT để chấm mã lỗi cho bảy box; đã tính cả bảy lượt xem dữ liệu vào ngân sách |
| QC #20–38 · lo3, lo4 | Đã chấm 19/19 trên bản sửa: 6 OK, 10 E6, 2 E4, 1 E3 | Tôi mở 19 box trên CVAT task 56/57, kiểm `pp_id`, xem cuboid và ảnh camera tại vị trí chiếu; kết quả ở `ket-qua/qc.csv` và `phong_qc_20_38.md` | #21 lo3 do Hân chốt OK; tôi ghi rõ xe gần che gần hết nên P2 không xác nhận độc lập toàn bộ box |
| Vòng 3 · Cyclist lo3 | Box `s05f24:p9`, pp_id 483: E1 riêng lẻ sau sửa | Task 56/job 66, cam08: người đi xe hai bánh trong hộp, mũi xe hướng trái; hướng hộp sau xoay π chỉ phải. Yaw gốc 3,2191 rad chỉ trái | Ghi một lượt audit; theo Hân giữ phép xoay lo3, chưa chỉnh riêng box này |
| Vòng 3 · lo6 | Chưa quyết định giữ phép sửa | File `lo6_fixed.json` dịch z −0,44 m trên 192 box; trung vị độ hở Car từ +0,518 về +0,078 m. Hai box kiểm `pp_id=295` và `341` có số đo mặt đất sau sửa −0,282 và −0,264 m | Xem view bên của hai box trên bản sau sửa; nếu thực sự chìm, mở thêm tối đa 2 box dự phòng khác frame trước khi đổi phép sửa |
| Cảnh báo script nghi báo nhầm | Cờ `L-XY` trên Car lo2 của bản đo đầu không đủ căn cứ | Tâm điểm Car có thể lệch vì LiDAR chỉ thấy mặt xe hướng cảm biến; quy tắc T3 đã chuyển sang Cyclist + Pedestrian | Không dùng chỉ số này một mình để sửa lo2 |
| Một box tôi đổi từ giữ sang sửa | Chưa có trường hợp đủ bằng chứng | Các lượt P2 vừa xem không cho thấy một quyết định đổi trên cùng box | Ghi sau khi có quan sát thật |

Tôi chưa chấm `OK` hoặc mã E cho **bảy box audit vòng 2 của P2**. `audit_log.csv` hiện ghi **29/40 lượt**: P1 dùng 21, P2 dùng 7 lượt xem dữ liệu cục bộ và 1 lượt mở pp_id 483 trên CVAT. Các dòng P2 vòng 2 để mã lỗi trống và ghi rõ chưa kiểm trong giao diện CVAT. Còn **11 lượt** theo nhật ký. Các box QC vừa xem không trừ ngân sách audit.

Tôi kiểm lại CVAT máy Phong: task **53** (lo3) có 183 cuboid và task **54** (lo4) có 170 cuboid, đều khớp nhãn pre-label gốc về class và hình học. Việc này không cho biết Huyền đã mở xem box hay chưa; Hân đã ghi các lượt P1 thay nhóm, còn tôi chưa thấy bản ghi riêng của P3.

Sau khi P1 tạo file sửa, tôi đối chiếu toàn bộ hình học: `lo3_fixed.json` chỉ đổi yaw của 38 Cyclist; `lo4_fixed.json` chỉ co giãn 135 Car theo ×1,17 và giữ đáy. Báo cáo sau sửa tái chạy khớp file nhóm, hai lô hết cờ theo script. Tôi tạo task xem bản sửa trên CVAT máy Phong: **lo3 task 56/job 66**, **lo4 task 57/job 67**. Tôi đã xem 19 box QC trên hai task này, không sửa cuboid. #21 được Hân chốt OK dù camera bị xe gần che; tôi ghi giới hạn quan sát trong `qc.csv`. Để kiểm Cyclist thứ hai ngoài mẫu QC, tôi mở pp_id 483 và thấy hướng hộp sau sửa ngược mũi xe ở cam08; Hân coi đây là lỗi lẻ, giữ phép xoay lo3 và chưa chỉnh riêng box.

## Exit ticket · Trước khi công bố đáp án

1. Lỗi cả lô cần chỉ số lặp lại trên nhiều box cùng class và lệch rõ so với lô đối chiếu. Ví dụ `L-Z` ở lo6 trước sửa: trung vị đáy Car cao hơn mặt đất **0,518 m** trên 117 box đo được, so với khoảng **0,079 m** ở năm lô khác. Một box có cờ E2 riêng lẻ chưa đủ để kết luận cả lô.
2. Sau `dz=-0.44`, trung vị độ hở Car lo6 xuống **0,078 m** và script không còn gắn `L-Z`. Tôi chưa thể giữ phép sửa chỉ từ trung vị: hai box khác được chọn để xác minh cho số đo **−0,282 m** và **−0,264 m**. Cần nhìn view bên trên bản sau sửa, rồi giữ nếu đáy bám mặt đường; nếu chúng thực sự bị kéo xuống, kiểm thêm box khác trước khi chỉnh hoặc hoàn tác.
3. Nếu một lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm xem hết 7 box và chọn **Hold**. Ghi số lượng thiếu vào `qc_shortfall` của lô trong `diagnosis.json`, nêu lý do trong `decision.md` và ghi các box đã xem vào `qc.csv`.

P1 đã tạo `diagnosis.json` và `decision.md`. Kết quả QC có nhiều E6 ở cả lo3 và lo4; box pp_id 483 ngoài mẫu còn E1 sau sửa. Theo quyết định của Hân, E1 tại 483 là lỗi lẻ và lo3 vẫn Release với phép xoay đã áp dụng. Tôi chưa có phần đối chiếu đáp án.
