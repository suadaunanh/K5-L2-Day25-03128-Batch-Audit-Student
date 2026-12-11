# Báo cáo cá nhân Day 25 · Nguyễn Thanh Phong

MSSV **2A202603119** · Vai **P2** · Nhóm **03128**

Tôi điền mã nhóm và cách so với năm lô còn lại vào `ket-qua/audit_plan.md`; sau khi P1 hoàn thiện script, tôi đối chiếu `batch_report.json` với dữ liệu gốc và rà ID các box trong danh sách T4. Danh sách 32 box của Hân có đúng frame, class, `pp_id`. Khi P1 đã mở và sửa lo1–lo4, tôi kiểm độc lập thêm lo3/lo4 trên các box khác. Kết quả kiểm số nằm trong `ket-qua/phong_review_lo1_lo2.md`, `phong_review_lo3_lo4.md` và `phong_review_lo6_vong3.md`.

| Phần | Kết luận hiện có | Dấu hiệu đã kiểm | Việc còn thiếu |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Coach cho bỏ qua | Không có frame Day 24 và CSV v1 được chỉ định; nhóm không chạy T1 và không điền số công sửa | Không có phép đo T1 để báo cáo |
| Vòng 1 · lo3, lo4 | lo3 nghi `L-YAW`; lo4 nghi `L-SIZE` | lo3: 7/17 Cyclist có Car gần lệch yaw >135°; lo4: 135 Car có trung vị 3,540 × 1,486 × 1,274 m, 0% trọn Bảng 4.3 | Tôi đã mở lại trên CVAT máy Phong 4 Cyclist lo3 và 3 Car lo4 mà P1 ghi ở vòng 2: xác nhận E3 ở 3 Car lo4, chưa xác nhận được E1 ở 4 Cyclist lo3; xem bảng kiểm sau khóa bên dưới |
| Vòng 2 · lo1, lo2 | P1 đã mở thay và ghi kết quả | `audit_log.csv`: 4 Cyclist lo1 lệch cùng hướng; lo2 có 2 vật thật và 2 lỗi lẻ khác kiểu | Tôi chưa mở các task trên máy Hân, không nhận kết quả này là quan sát của P2 |
| Kiểm độc lập lo3, lo4 | Bốn Cyclist lo3 vòng 2 chưa đủ rõ để chấm E1; lo4 có thêm bằng chứng số ủng hộ box nhỏ | Tôi xem 4 Cyclist lo3 qua ảnh camera và 3 Car lo4 qua biểu đồ LiDAR từ dữ liệu cục bộ; ở lo4, số điểm trong ba box tăng 376→751, 119→239 và 291→1114 sau scale 1,17. Box lo3 pp_id 483 được mở riêng ở vòng 3 | Bảy box vòng 2 vẫn không có mã lỗi vì chưa kiểm được trực tiếp trong CVAT; cả bảy đã tính vào ngân sách |
| QC #20–38 · lo3, lo4 | Đã chấm 19/19 trên bản sửa: 6 OK, 10 E6, 2 E4, 1 E3 | Tôi mở 19 box trên CVAT task 56/57, kiểm `pp_id`, xem cuboid và ảnh camera tại vị trí chiếu; kết quả ở `ket-qua/qc.csv` và `phong_qc_20_38.md` | #21 lo3 do Hân chốt OK; tôi ghi rõ xe gần che gần hết nên P2 không xác nhận độc lập toàn bộ box |
| Vòng 3 · Cyclist lo3 | Box `s05f24:p9`, pp_id 483: E1 riêng lẻ sau sửa | Task 56/job 66, cam08: người đi xe hai bánh trong hộp, mũi xe hướng trái; hướng hộp sau xoay π chỉ phải. Yaw gốc 3,2191 rad chỉ trái | Ghi một lượt audit; theo Hân giữ phép xoay lo3, chưa chỉnh riêng box này |
| Vòng 3 · lo6 | Nhóm giữ phép sửa và Release; tôi chưa tự xác minh hai box nghi thấp | File `lo6_fixed.json` dịch z −0,44 m trên 192 box; trung vị độ hở Car từ +0,518 về +0,078 m. Mẫu QC lo6 đủ 11/11, không có E2. Hai box `pp_id=295` và `341` có số đo mặt đất sau sửa −0,282 và −0,264 m | Tôi chưa mở view bên của hai box này trên bản sau sửa, nên không nhận kết luận về đáy của chúng là quan sát của P2 |
| Cảnh báo script nghi báo nhầm | Cờ `L-XY` trên Car lo2 của bản đo đầu không đủ căn cứ | Tâm điểm Car có thể lệch vì LiDAR chỉ thấy mặt xe hướng cảm biến; quy tắc T3 đã chuyển sang Cyclist + Pedestrian | Không dùng chỉ số này một mình để sửa lo2 |
| Một box tôi đổi từ giữ sang sửa | Chưa có trường hợp đủ bằng chứng | Các lượt P2 vừa xem không cho thấy một quyết định đổi trên cùng box | Ghi sau khi có quan sát thật |

Tôi chưa chấm `OK` hoặc mã E cho **bảy box audit vòng 2 của P2**. Tại `lock-d25`, `audit_log.csv` ghi **29/40 lượt**: P1 dùng 21, P2 dùng 7 lượt xem dữ liệu cục bộ và 1 lượt mở pp_id 483 trên CVAT; còn **11 lượt** ở thời điểm đó. Các dòng P2 vòng 2 để mã lỗi trống và ghi rõ giới hạn kiểm tra. Sau khóa tôi mở lại 7 box P1 đã ghi; nếu tính cả các lần mở lại này thì dùng **36/40**, còn **4 lượt**. Box QC không trừ ngân sách audit.

Tôi kiểm lại CVAT máy Phong: task **53** (lo3) có 183 cuboid và task **54** (lo4) có 170 cuboid, đều khớp nhãn pre-label gốc về class và hình học. Việc này không cho biết Huyền đã mở xem box hay chưa; Hân đã ghi các lượt P1 thay nhóm, còn tôi chưa thấy bản ghi riêng của P3.

Sau khi P1 tạo file sửa, tôi đối chiếu toàn bộ hình học: `lo3_fixed.json` chỉ đổi yaw của 38 Cyclist; `lo4_fixed.json` chỉ co giãn 135 Car theo ×1,17 và giữ đáy. Báo cáo sau sửa tái chạy khớp file nhóm, hai lô hết cờ theo script. Tôi tạo task xem bản sửa trên CVAT máy Phong: **lo3 task 56/job 66**, **lo4 task 57/job 67**. Tôi đã xem 19 box QC trên hai task này, không sửa cuboid. #21 được Hân chốt OK dù camera bị xe gần che; tôi ghi giới hạn quan sát trong `qc.csv`. Để kiểm Cyclist thứ hai ngoài mẫu QC, tôi mở pp_id 483 và thấy hướng hộp sau sửa ngược mũi xe ở cam08; Hân coi đây là lỗi lẻ, giữ phép xoay lo3 và chưa chỉnh riêng box.

## Kiểm lại bảy box P1 đã mở ở vòng 2, sau `lock-d25`

Tôi mở task gốc lo3 **53/job 63** và lo4 **54/job 64** trên CVAT máy Phong, kiểm từng `frame`, `box_id`, `pp_id` và hình học khớp `data/lo<n>/prelabel.json`. Tôi xem hộp trong CVAT và chiếu các điểm LiDAR nằm trong hộp lên ảnh camera bằng `calib.json`. Ảnh kiểm chỉ lưu ở `local/`, không đưa vào hồ sơ nộp. Đây là **bảy lượt mở lại sau khóa và sau tag `submit-d25`**; nếu cộng theo luật một lần mở một lượt, tổng số lượt đã dùng là **36/40** (29 lượt ghi trong `audit_log.csv` tại khóa bài và 7 lượt kiểm lại). Phần kiểm lại này là ghi chú bổ sung trên `main`, không nằm trong commit đã gắn tag nộp. Tôi không sửa nhật ký và quyết định đã khóa.

| Lô | Box P1 đã ghi | Quan sát độc lập trên máy Phong | Kết quả kiểm lại |
| --- | --- | --- | --- |
| lo3 | `s01f33:p23`, pp_id 802 | 126 điểm trong hộp chiếu lên nhóm xe hai bánh/người cạnh bốt ở cam07; nhiều vật chồng nhau, cam01 chỉ thấy mép bốt và cây. | Không tách chắc xe đích và đầu xe để xác nhận E1. |
| lo3 | `s03f14:p25`, pp_id 787 | 75 điểm chiếu lên người sát tường xanh và bồn cây ở cam01/cam08; phần xe hai bánh không rõ. | Không xác nhận được hướng đầu xe, nên chưa xác nhận E1. |
| lo3 | `s03f45:p3`, pp_id 957 | 74 điểm chiếu lên cây/bụi sau lan can ở cam01/cam07; không thấy rõ người đi xe hai bánh trong vùng chiếu. | Không xác nhận E1; nghi box bám nền, cần xem lại nếu muốn chấm mã lỗi lẻ. |
| lo3 | `s05f24:p26`, pp_id 326 | 28 điểm trên vật nhỏ gần ô tô ở cam06; vật thể bị che và không đọc được đầu xe. | Không xác nhận E1. |
| lo4 | `s04f07:p6`, pp_id 156 | Cam08 thấy xe van: nóc xe và một phần thân vượt hộp gốc; hộp sau scale ôm thêm điểm, 2.424→4.414 điểm. | Xác nhận E3: hộp gốc nhỏ. |
| lo4 | `s05f09:p5`, pp_id 419 | Cam08/cam09 thấy minivan trắng: mũi và nóc xe vượt hộp gốc; số điểm trong hộp tăng 1.160→2.403 sau scale. | Xác nhận E3: hộp gốc nhỏ. |
| lo4 | `s04f27:p7`, pp_id 405 | Cam05/cam06 thấy nóc và phần đầu xe vượt mép hộp gốc; lan can che phần thấp, số điểm tăng 1.086→2.489 sau scale. | Xác nhận E3: hộp gốc nhỏ. |

Kết quả lo4 **ủng hộ** ba dòng E3 P1 ghi trong `audit_log.csv`. Kết quả lo3 **không tái xác nhận được** nhận xét E1 của P1 từ các góc camera trên máy Phong; điều này chưa đủ để phủ định quan sát của P1 trên máy Hân hoặc tự đổi phán quyết lô. Số đo cả lô và mẫu QC vẫn được trình bày theo quyết định nhóm; riêng bốn box này cần phân biệt giữa nhận xét của P1 và điều tôi tự nhìn thấy.

## Exit ticket · Trước khi công bố đáp án

1. Lỗi cả lô cần chỉ số lặp lại trên nhiều box cùng class và lệch rõ so với lô đối chiếu. Ví dụ `L-Z` ở lo6 trước sửa: trung vị đáy Car cao hơn mặt đất **0,518 m** trên 117 box đo được, so với khoảng **0,079 m** ở năm lô khác. Một box có cờ E2 riêng lẻ chưa đủ để kết luận cả lô.
2. Sau `dz=-0.44`, trung vị độ hở Car lo6 xuống **0,078 m** và script không còn gắn `L-Z`. Mẫu QC sau sửa đủ 11/11 và không có E2; nhóm dùng kết quả đó để giữ phép sửa. Riêng tôi chưa xác minh bằng view bên hai box `pp_id=295`, `341` có số đo mặt đất **−0,282 m** và **−0,264 m**, nên không thể khẳng định đáy của chúng đúng chỉ từ số đo.
3. Nếu một lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm xem hết 7 box và chọn **Hold**. Ghi số lượng thiếu vào `qc_shortfall` của lô trong `diagnosis.json`, nêu lý do trong `decision.md` và ghi các box đã xem vào `qc.csv`.

P1 đã tạo `diagnosis.json` và `decision.md`. Kết quả QC có nhiều E6 ở cả lo3 và lo4; box pp_id 483 ngoài mẫu còn E1 sau sửa. Theo quyết định của Hân, E1 tại 483 là lỗi lẻ và lo3 vẫn Release với phép xoay đã áp dụng.

## Sau T7–T8

Coach xác nhận T1 được bỏ qua vì frame Day 24 và CSV v1 là phần dự phòng. Đáp án T7 là ground truth riêng để chấm nên không được công bố; tôi không có căn cứ đối chiếu phán quyết của nhóm với đáp án. Từ dữ liệu nhóm đã mở, tôi tự nhận ra hai giới hạn: script không bắt được nhiều box ma E6 (29/60 box QC), và phép xoay yaw cho cả class Cyclist ở lo3 làm box pp_id 483 vốn đúng hướng trở thành E1. Lượt mở lại bảy box P1 sau khóa xác nhận ba Car lo4 có hộp gốc nhỏ, nhưng không cho phép tôi tự xác nhận bốn mã E1 lo3 vì không thấy rõ đầu xe đích. Nhóm vẫn giữ sáu quyết định Release theo bằng chứng đã ghi ở `decision.md` và báo cáo nhóm.
