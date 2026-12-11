# Kế hoạch kiểm định · Nhóm 03128

Viết trước khi chạy script trên dữ liệu thật. Lúc viết, nhóm chỉ xem số box theo class (`check_setup.py --counts`):

| Lô | Frame | Car | Cyclist | Pedestrian | Truck | Bus |
|---|---:|---:|---:|---:|---:|---:|
| lo1 | 6 | 142 | 69 | 9 | 0 | 0 |
| lo2 | 6 | 82 | 34 | 14 | 11 | 4 |
| lo3 | 6 | 138 | 38 | 7 | 0 | 0 |
| lo4 | 6 | 135 | 30 | 5 | 0 | 0 |
| lo5 | 6 | 123 | 49 | 10 | 0 | 0 |
| lo6 | 6 | 128 | 59 | 5 | 0 | 0 |

Hệ quả cho kế hoạch: Car (82–142 box/lô) là class chính để so giữa các lô. Cyclist (30–69) đủ để đo hướng. Pedestrian chỉ 5–14 box/lô nên không đủ để kết luận lỗi cả lô một mình. Truck và Bus chỉ có ở lo2, không có lô đối chiếu.

"Lô đối chiếu" của một lô là 5 lô còn lại; "trung vị đối chiếu" là trung vị của chỉ số đó trên 5 lô ấy. P1 cần xuất các giá trị đối chiếu (ví dụ `other_lot_medians`) trong `batch_report.json` để P2 kiểm lại được.

## 1. Giả thuyết (≥ 3, mỗi giả thuyết có cách bác bỏ)

- **H1 · L-Z:** có ít nhất một lô mà Car bị nâng hoặc hạ cả class, vì lỗi độ cao là lỗi cả lô dễ xảy ra nhất khi model hoặc calib lệch trục z. Chấp nhận nếu trong lô đó trung vị (đáy box − mặt đất quanh box) của Car lệch quá 0,25 m **và** trung vị đáy Car lệch quá 0,20 m so với trung vị đối chiếu. **Bác bỏ** nếu ở cả 6 lô, |trung vị đáy Car − mặt đất| ≤ 0,15 m và lệch so với trung vị đối chiếu ≤ 0,10 m.
- **H2 · L-SIZE:** có ít nhất một lô mà kích thước Car bị co hoặc giãn theo một hệ số chung. Chấp nhận nếu trung vị dài, rộng hoặc cao của Car lệch quá 8 % so với trung vị đối chiếu, hoặc nằm ngoài Bảng 4.3. **Bác bỏ** nếu ở cả 6 lô, mọi trung vị dài/rộng/cao của Car lệch ≤ 5 % so với trung vị đối chiếu và tỉ lệ box Car trong Bảng 4.3 chênh ≤ 0,10 so với trung vị đối chiếu.
- **H3 · L-XY:** có ít nhất một lô mà box bị dịch ngang theo cùng một hướng. Chấp nhận nếu véc-tơ trung vị (tâm điểm LiDAR trong box − tâm box) của Car dài quá 0,30 m, trong khi ở các lô đối chiếu ≤ 0,15 m. **Bác bỏ** nếu ở cả 6 lô véc-tơ này ≤ 0,15 m.
- **H4 · L-YAW:** có ít nhất một lô mà hướng bị quay ngược trên cả class. Chấp nhận nếu tỉ lệ Cyclist lệch yaw > 135° so với Car gần nhất trong 8 m đạt ≥ 0,30 (trên ≥ 5 Cyclist có Car gần), trong khi trung vị đối chiếu ≤ 0,15, **và** ít nhất 2 box được xác nhận ngược hướng trên ảnh camera. **Bác bỏ** nếu cả 6 lô có tỉ lệ ≤ 0,15, hoặc camera cho thấy Cyclist đó đi ngược chiều thật.
- **H5 · Lỗi của model, không phải của lô:** nếu một chỉ số lệch như nhau ở cả 6 lô (ví dụ cả 6 lô có đáy Car cao hơn mặt đất cùng khoảng), đó là điểm yếu của model, ghi vào `model_defect_report.md`, không gắn lỗi cả lô cho riêng lô nào. **Bác bỏ** nếu độ lệch chỉ xuất hiện ở 1–2 lô và các lô còn lại nằm trong ngưỡng.

## 2. Thống kê sẽ tính (script)

| Chỉ số | Theo class | So với | Ngưỡng cảnh báo |
|---|---|---|---|
| Trung vị đáy box (z − h/2) | Car, Cyclist, Pedestrian, Truck, Bus | Đáy tham chiếu trong README và trung vị đối chiếu | Lệch tham chiếu > 0,25 m, hoặc lệch đối chiếu > 0,20 m |
| Trung vị (đáy box − mặt đất quanh box, `ctx.ground_z`) | như trên | 0 m | \|lệch\| > 0,25 m |
| Trung vị dài, rộng, cao | như trên | Bảng 4.3 và trung vị đối chiếu | Ngoài Bảng 4.3, hoặc lệch đối chiếu > 8 % |
| Tỉ lệ box nằm trong Bảng 4.3 | như trên | Trung vị đối chiếu | Thấp hơn đối chiếu > 0,20 |
| Véc-tơ trung vị (tâm điểm LiDAR trong box − tâm box) | Car, Cyclist | 0 m và lô đối chiếu | Dài > 0,30 m |
| Tỉ lệ Cyclist lệch yaw > 135° so với Car gần nhất trong 8 m | Cyclist | Trung vị đối chiếu | ≥ 0,30 |
| Tỉ lệ box có cờ E2, E3, E6 | Mọi class | Trung vị đối chiếu | Gấp ≥ 2 lần đối chiếu (chỉ để chọn box mở, không tự kết luận) |

Điều kiện chung: chỉ xét box trong bán kính ngang 50 m; một class cần **≥ 5 box** (với chỉ số mặt đất và điểm LiDAR: ≥ 5 box đo được) mới được dùng để cảnh báo. Truck và Bus ở lo2 không có lô đối chiếu, chỉ so với Bảng 4.3 và mặt đất, và không đủ một mình để kết luận lỗi cả lô.

Ngưỡng được soạn với trợ giúp của AI (chỉ đưa số đếm box và tài liệu của lab, không đưa dữ liệu VF). Nhóm kiểm lại bằng bộ kiểm thử trên dữ liệu mô phỏng trong `tests/` và bằng so sánh giữa 6 lô ở T3; ngưỡng nào đổi sẽ ghi ở mục 5.

## 3. Ngân sách 40 lần mở box

| Batch | T1 đã mở | Vòng 2 | Vòng 3 | Dự phòng | Tổng |
|---|---:|---:|---:|---:|---:|
| lo1 | 0 | 4 | 2 | 0 | 6 |
| lo2 | 0 | 4 | 2 | 1 | 7 |
| lo3 | 0 | 4 | 2 | 0 | 6 |
| lo4 | 0 | 4 | 2 | 0 | 6 |
| lo5 | 0 | 4 | 2 | 0 | 6 |
| lo6 | 0 | 4 | 2 | 0 | 6 |
| Chung (chưa gán) | 0 | 0 | 0 | 3 | 3 |
| **Cộng** | **0** | **24** | **12** | **4** | **40** |

T1 dùng frame Day 24, không mở box của 6 lô hôm nay. Vòng 1 chỉ đọc báo cáo script, không mở box. lo2 được thêm 1 lượt dự phòng vì có Truck và Bus không có lô đối chiếu.

Cách rút box ở vòng 2, mỗi lô 4 lượt:
- **Lô có cảnh báo lỗi cả lô:** 1 box có độ lệch lớn nhất theo chỉ số bị cảnh báo, rồi tối đa 3 box khác cùng class ở frame khác để xác nhận (tổng ≤ 4). Xem view bên; với L-YAW xem ảnh camera.
- **Lô không có cảnh báo:** 2 box có cờ E2/E3/E6 nặng nhất trong `flags.csv` + 2 box Car ngẫu nhiên, seed là mã nhóm, để tránh bỏ sót.

Vòng 3, mỗi lô 2 lượt: sau khi sửa, mở 2 box **khác** các box đã mở ở vòng 2 để xác minh. Lô không sửa thì 2 lượt này chuyển vào dự phòng chung.

Mỗi lần mở ghi một dòng `opened=Y` kèm mã vai trong `audit_log.csv` (P3 giữ sổ). Trước khi dùng dự phòng, báo P3 để cập nhật số lượt còn lại.

## 4. Khi nào dừng, khi nào kết luận

- **Script cảnh báo một lô:** mở tối đa 4 box (1 + 3 xác nhận), xem view bên và camera để xác nhận trước khi sửa cả lô. Nếu ≥ 3/4 box cho thấy cùng một lỗi theo cùng hướng thì sửa cả lô bằng `fix_lot.py`, với tham số là độ lệch trung vị đo được (không phải số đo trên một box).
- **Coi lô không có lỗi cả lô** khi không có quy tắc cả lô nào cảnh báo, mọi chỉ số nằm trong ngưỡng ở mục 2 so với trung vị đối chiếu, và 4 box mở ở vòng 2 không cho thấy cùng một lỗi lặp lại. Lỗi lẻ (E5, E6, vài box sai) ghi vào phiếu lỗi, không làm lô thành lỗi cả lô.
- **Kết luận là lỗi cả lô** khi đồng thời: (a) script cảnh báo trên một class có ≥ 5 box; (b) độ lệch rõ hơn hẳn 5 lô đối chiếu theo ngưỡng ở mục 2; (c) ≥ 3 trong các box đã mở cho thấy cùng lỗi (với L-YAW: ≥ 2 box xác nhận bằng camera). Thiếu (c) vì hết lượt hoặc bằng chứng mơ hồ thì chọn **Hold** và ghi nguyên nhân gốc.
- **Giữ hay hoàn tác phép sửa:** chạy lại `batch_checks.py --fixed ket-qua`. Giữ phép sửa nếu chỉ số bị cảnh báo về trong ngưỡng và 2 box xác minh ở vòng 3 đúng. Hoàn tác nếu chỉ số xấu đi, hoặc box xác minh bị kéo lệch.
- **Dừng mở box** khi lô đã đạt một trong hai kết luận trên, hoặc khi dùng hết lượt của lô; chỉ dùng dự phòng chung cho lô đang có cảnh báo chưa xác nhận xong.

## 5. Thay đổi sau khóa (ghi giờ và lý do)

- thay đổi 11:44 ngày 11/12/2026: điền mã nhóm 03128 và làm rõ `other_lot_medians` là số liệu P1 cần xuất để kiểm chứng đối chiếu; không đổi giả thuyết, ngưỡng hay ngân sách của bản nháp đã push.
- thay đổi 11:52 ngày 11/12/2026: L-Z chỉ bật cờ khi khoảng hở với mặt đất quanh box **và** khoảng hở với điểm thấp nhất dưới box đều > 0,25 m; so với lô khác dùng khoảng hở mặt đất thay cho đáy box; đáy tham chiếu VF chỉ ghi làm bằng chứng. Vì đáy Cyclist thay đổi theo địa hình (−1,58 đến −1,14 m giữa các lô) làm cả 6 lô bị báo L-Z, và vòng mặt đất bắt nhầm mặt đường khi Cyclist đứng trên vỉa hè.
- thay đổi 11:52 ngày 11/12/2026: L-XY đo trên Cyclist + Pedestrian gộp, ngưỡng 0,20 m (thay cho mọi class, 0,30 m); Car chỉ ghi số. Vì tâm điểm của Car lệch 0,9–1,2 m ở mọi lô do LiDAR chỉ thấy một mặt xe.
- thay đổi 11:52 ngày 11/12/2026: L-YAW thêm điều kiện số Cyclist lệch > 135° chiếm ≥ 60 % trong (lệch > 135° + lệch < 45°). Vì xe đi hai chiều là bình thường: tỉ lệ ngược tự nhiên ở các lô là 0,13–0,37.
- thay đổi 11:52 ngày 11/12/2026: một class cần ≥ 12 box (thay cho ≥ 5) mới được bật cờ cả lô; class ít box hơn vẫn đo và ghi `"weak": true`. Vì Pedestrian (5–13 box), Truck (8) và Bus (2) tạo cảnh báo không ổn định, đúng như kế hoạch đã nêu là không đủ để kết luận một mình.
- thay đổi 20:15 ngày 11/12/2026: sau khi P1 đã mở và sửa lo3/lo4, P2 kiểm độc lập 4 Cyclist lo3 và 3 Car lo4 trên dữ liệu camera/LiDAR cục bộ; ghi cả 7 lượt vào `audit_log.csv` để không vượt ngân sách, nhưng để mã lỗi trống vì không có giao diện CVAT. Tổng đã dùng 28/40, còn 12. Box lo3 `s05f12`, `pp_id=739` đã nằm trong lượt P2 vòng 2 nên không dùng lại làm box vòng 3; xem đề nghị thay thế trong `phong_review_lo3_lo4.md`. Đây là thay đổi cách dùng lượt, không đổi ngưỡng hay giả thuyết đã khóa.
- thay đổi 18:10–19:40 ngày 11/12/2026: P1 mở box vòng 2 của cả 6 lô trên CVAT máy P1 (lo1 5, lo2 4, lo3 4, lo4 3, lo5 1, lo6 4), thay cho chia lô theo người ở `TEAM.md`, vì task lo1/lo2 chỉ có trên máy P1 và kết quả vòng 2 của người khác chưa có khi cần sửa. lo4 dừng ở 3 box vì 3/3 đã cùng dấu hiệu (đủ điều kiện c ở mục 4); lo5 không có cờ nên chỉ mở 1 Pedestrian cho phiếu TK-2.
- thay đổi 20:25 ngày 11/12/2026: vòng 3 dùng mẫu QC trên tệp cuối làm box xác minh thay cho 2 lượt mở riêng mỗi lô đã sửa: lo1 9 box (task 44), lo3 11, lo4 8, lo6 11 (task 41), đều khác các box đã mở ở vòng 2. Vì QC phải xem các box này trên bản sửa, và cách này có nhiều box xác minh hơn 2 box/lô mà không dùng thêm lượt (giữ 28/40). Điều kiện giữ phép sửa ở mục 4 không đổi: chỉ số về trong ngưỡng và box xác minh đúng; box QC nào sai theo hướng phép sửa thì xem lại tham số.
- thay đổi 20:46 ngày 11/12/2026: bổ sung đối chiếu hình chiếu LiDAR trước/sau của lo1 vì P3 ở mạng khác. Hai box ban đầu được ghi riêng là đối chiếu từ dữ liệu cục bộ; kiểm tra ngang 9 box theo mẫu QC đã rút để chỉ ra các ca cần ưu tiên trong CVAT. Không tăng lượt mở CVAT, không gán mã vai P3 và chưa chấm QC trong lượt đối chiếu này. Phép dịch áp cho mọi class nên cần xem lại các box Car mất điểm ở `s03f49:p27`, `s03f49:p32` cùng Cyclist `s01f29:p22` trước khi chốt.
- thay đổi ngày 11/12/2026: P2 mở thêm Cyclist lo3 `s05f24:p9`, pp_id 483, trên task 56/job 66 bản sửa để kiểm yaw sau xoay. Cam08 cho thấy hướng hộp ngược mũi xe, ghi E1 riêng trong `audit_log.csv`; tổng `opened=Y` là 29/40. QC #21 `s01f33:p12` được xem lại nhưng camera bị xe gần che gần hết; giữ trống mã thay vì đoán OK hay lỗi. Cần xét bằng chứng E1 mới trước khi chốt phép sửa lo3.
- cập nhật ngày 11/12/2026 theo Hân: QC #21 ghi OK kèm ghi chú bị xe gần che; P2 không xác nhận độc lập được toàn bộ box. Cyclist pp_id 483 là E1 riêng lẻ còn lại sau sửa, giữ phép xoay lo3 và phán quyết Release; chưa chỉnh riêng box. Mẫu QC đã chấm 46/60, ngân sách audit vẫn 29/40.
- thay đổi 21:00 ngày 11/12/2026: so lại 60 box QC với nhật ký vòng 2. Box lo6 `s03f57:p22` (`pp_id=646`) có trong cả hai. Giữ mẫu QC theo seed 03128 và dùng ít nhất hai box khác của lo6 trong mẫu này để tính xác minh vòng 3.
