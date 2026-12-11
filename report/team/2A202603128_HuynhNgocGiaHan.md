# Báo cáo cá nhân Day 25 · Huỳnh Ngọc Gia Hân

MSSV **2A202603128** · Vai **P1**

## Phần việc

- **Script:** viết quy tắc L-Z, L-SIZE, L-XY, L-YAW và phần so với 5 lô còn lại trong [batch_checks.py](../../src/batch_checks.py). Báo cáo giữ số đo của mọi lô, kể cả lô không có cờ. Ngưỡng và giới hạn nằm trong [ghi chú script](../../ket-qua/script_note.md). 20 test qua.
- **Công cụ sửa:** chỉnh [fix_lot.py](../../src/fix_lot.py) để chỉ cập nhật trường hình học chịu tác động của phép sửa và báo số box thực sự thay đổi.
- **Máy chung:** giữ đủ 6 lô, chạy [báo cáo trước sửa](../../ket-qua/batch_report.json) trên 1.060 box trong 50 m và [báo cáo sau sửa](../../ket-qua/batch_report_sau_sua.json).
- **Mở box:** mở 21/21 lượt `opened=Y` của nhóm trên CVAT máy P1 (lo1 5, lo2 4, lo3 4, lo4 3, lo5 1, lo6 4), vì các task lo1/lo2 chỉ có trên máy P1 và kết quả vòng 2 của lô khác chưa có khi cần sửa.
- **Sửa và quyết định:** áp 4 phép sửa cả lô (lo1, lo3, lo4, lo6), ghi [audit_log.csv](../../ket-qua/audit_log.csv) và [fix_log.csv](../../ket-qua/fix_log.csv), soạn [diagnosis.json](../../ket-qua/diagnosis.json), [decision.md](../../ket-qua/decision.md), rút mẫu QC 60 box (seed "03128"), nháp 3 phiếu lỗi, [báo cáo lỗi model](../../ket-qua/model_defect_report.md), [báo cáo nhóm](group_report.md) và slide.

## Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Chưa có kết quả T1 của nhóm | Chưa có số giữ, sửa, xóa, thêm | P2 phụ trách; cần frame Day 24 và CSV v1 do Coach chỉ định |
| Vòng 1 · lo1, lo2 | lo1: **L-XY**. lo2: **L-NONE**, kích thước lệch là do cảnh khác | lo1: tâm điểm LiDAR của Cyclist + Pedestrian lệch tâm box (−0,178; +0,227) m, độ lớn 0,288 m trên 72 box; năm lô khác 0,01–0,03 m. lo2: tỉ lệ kích thước so với lô khác không đều (Car 1,09 / 1,06 / 1,04; Cyclist 1,03 / 1,13 / 0,84). | Đã mở: lo1 4/4 Cyclist lệch cùng hướng −x/+y → sửa `--dx -0.34 --dy 0.37`, lệch còn 0,017 m. lo2 4 box lạ nhất: van 5,86 m và vật thấp 0,92 m là vật thật, 2 Cyclist lỗi lẻ E2 khác kiểu → Release. |
| Vòng 2 · lo6 | **L-Z**: cả lô bị nâng ~0,5 m; hạ 192 box 0,44 m | 4/4 box mở lơ lửng ~0,5 m. Trung vị độ hở Car 0,518 → 0,078 m (lô khác 0,079), Cyclist 0,555 → 0,115 m. Cả 6 frame nâng đều +0,43 đến +0,63 m. | Hai box xác minh pp_id 295, 341 còn thấp hơn mặt đất ~0,26 m sau sửa; thử `--dz -0.40` chỉ bớt 0,04 m nên là nhiễu riêng của hai box, giữ −0,44. Xem lại trong QC lo6 (11 box). |
| Vòng 3 · lo5 | Không có lỗi cả lô; Release | Script không gắn cờ cả lô. Cảnh báo yếu trên 10 Pedestrian: đáy cao hơn mặt đất 0,49 m. Mở pp_id 124: lơ lửng (đáy −0,85 m, mặt đất quanh box −1,91 m). | Ghi phiếu [TK-2](../../ket-qua/tickets/TK-2.md); dưới 12 box nên không kết luận lỗi cả lô. Dưới box vẫn có điểm cao hơn mặt đường, có thể người đứng trên bậc: cần camera nếu bị hỏi. |
| Một cảnh báo script tôi cho là nhầm | Cờ **L-SIZE của lo2** (so với lô khác) là báo nhầm | Ba tỉ lệ dài/rộng/cao không bằng nhau, nên không giống một hệ số co giãn chung như lo4 (0,88 / 0,86 / 0,85). 4 box mở không cho thấy lỗi lặp lại. Bản đầu của script còn báo L-Z ở cả 6 lô (so với đáy VF cố định) và L-Z nhầm ở Cyclist lo1 đứng trên vỉa hè. | Đã bỏ mốc VF khỏi điều kiện bật cờ, thêm điều kiện `column_floor`. Với lo2, script vẫn còn cờ sau sửa; nhóm bác bằng box mở và ghi trong `diagnosis.json`. |
| Một box tôi định giữ nhưng xem kỹ lại phải sửa | lo1 `s01f59:p40` (pp_id 233) | Box Car cỡ thật (3,85 × 1,63 m), hướng hợp lý, nhiều điểm nên dễ giữ. Xem kỹ: box bao trùm vị trí cảm biến, cách 0,5 m; điểm trong box là thân xe thu dữ liệu → box ma (E6). | Không xóa trong tệp sửa vì là lỗi lẻ; ghi phiếu [TK-1](../../ket-qua/tickets/TK-1.md) (32 box như vậy ở 6 lô). |

**Một điều tôi đổi hoặc vẫn còn phân vân:** tôi đổi lo2 từ Hold sang Release sau khi mở 4 box, vì box mở cho thấy vật thật và lỗi lẻ khác kiểu, không có lỗi lặp cả class. Tôi vẫn còn phân vân về hai box lo6 (295, 341) thấp ~0,26 m sau sửa: nếu QC lo6 cho thấy nhiều box bị lún thì phải giảm độ hạ.

**Điều tôi bỏ sót** (nhóm không có đáp án T7; tự đối chiếu bằng QC): script của tôi không có quy tắc nào bắt box ma trên hàng cây, hàng rào, lan can. Cờ E6 chỉ bắt box dưới 5 điểm, trong khi QC cho thấy 29/60 box trên tệp cuối là box ma (lo1 6/9, lo5 7/11, lo6 6/11), ví dụ lo6 `s04f47:p16` (pp_id 641) dải điểm trùng hàng rào. Ở lo3, xoay 180° cả class Cyclist làm sai box pp_id 483 vốn đúng hướng; tôi giữ phép sửa vì tỉ lệ Cyclist ngược của cả lô về 30 % như lô khác, và ghi box đó là lỗi lẻ.

## Exit ticket

1. **Lỗi cả lô khác lỗi một box ở chỗ nó lặp lại cùng một hướng trên cả một class và lệch rõ so với các lô khác.** Ví dụ `L-Z` ở lo6: trung vị khoảng hở giữa đáy box Car và mặt đất quanh box là 0,518 m trên 117 box, trong khi 5 lô khác chỉ 0,05–0,14 m; Cyclist cùng lô cũng 0,555 m. Người khác xác minh bằng `batch_report.json` (lo6, `median_ground_gap_car`) hoặc mở bất kỳ box nào của lô trong view bên. Ngược lại, box Pedestrian lo5 pp_id 124 lơ lửng là lỗi một box: Car cùng lô chỉ +0,14 m và Pedestrian chỉ có 10 box.
2. **Giữ phép sửa khi chỉ số bị cảnh báo về mức của các lô khác mà không làm xấu chỉ số khác, và box khác cũng đúng.** Ví dụ lo1: độ lệch tâm điểm Cyclist + Pedestrian từ 0,288 m về 0,017 m (lô khác 0,01–0,03 m), kích thước và mặt đất không đổi, lo1 hết cờ trong `batch_report_sau_sua.json`. Xác minh trên box khác các box đã mở: QC lo1 có 9 box trên task bản sửa, trong đó Cyclist pp_id 144 và 802; đám điểm phải nằm giữa box khi nhìn từ trên. Nếu đám điểm lệch sang phía ngược lại thì phép sửa quá tay và phải hoàn tác hoặc giảm tham số.
3. **Chọn Hold** cho lô đó và giữ Hold đến lúc nộp. Xem hết 7 box trong `qc.csv`; ghi `qc_shortfall` (ví dụ "Còn 7 box trong bán kính 50 m sau sửa") và `root_cause` ở mục của lô trong `diagnosis.json`, ghi lý do và số box thực tế trong `decision.md`. Lệnh rút mẫu bù số box còn thiếu từ lô khác cho đủ 60.
