# Báo cáo nhóm · Day 25

- **Mã nhóm:** 03128 · **Lớp:** 2a · level L23
- **Thành viên và phân công:** [TEAM.md](../../TEAM.md) (P1–P4). Nhật ký chỉ ghi mã vai.
- **Bằng chứng:** [ket-qua/](../../ket-qua/)

## 1. Kết quả 6 batch

1.060 box trong bán kính 50 m. Script (`src/batch_checks.py`) so từng lô với 5 lô còn lại và Bảng 4.3; box mở trong CVAT xác nhận trước khi sửa.

| Batch | Chẩn đoán ban đầu (script) | Box mở (vòng 2) | Phép sửa giữ lại | Sau sửa | QC | Quyết định |
|---|---|---|---|---|---|---|
| lo1 | L-XY: tâm điểm Cyclist + Pedestrian lệch tâm box 0,288 m (lô khác 0,01–0,03) | 4/4 Cyclist lệch cùng hướng −x/+y; 1 Car là box ma (E6) | `--dx -0.34 --dy 0.37` (220 box) | lệch còn 0,017 m | 7/9 lỗi chính (E6 6, E4 1) | Release |
| lo2 | L-SIZE (so lô khác): Car 1,09/1,06/1,04, Cyclist 1,03/1,13/0,84 | 4 box lạ nhất: 2 vật thật (van 5,86 m, vật thấp 0,92 m), 2 lỗi lẻ E2 khác kiểu | không sửa | – | 2/10 (E2 2), 0 E6 | Release (L-NONE) |
| lo3 | L-YAW: 7/17 Cyclist ngược với Car gần, chiếm 70 % (lô khác 23–48 %) | P1 ghi 4/4 Cyclist ngược đầu–đuôi trên camera (E1); xem giới hạn kiểm lại sau khóa ở mục 5 | `--class Cyclist --dyaw π` (38 box) | ngược 0,18, chiếm 30 % | 8/11 (E6 5, E4 2, E3 1) | Release |
| lo4 | L-SIZE: Car 3,54 × 1,49 × 1,27 m, 0 % trong Bảng 4.3, tỉ lệ 0,88/0,86/0,85 | 3/3 Car có điểm tràn ra ngoài box (E3) | `--class Car --scale-l/w/h 1.17 --keep-base` (135 box) | tỉ lệ 1,02/1,00/1,00; 61 % trong bảng | 5/8 (E6 5) | Release |
| lo5 | không cờ; Pedestrian +0,49 m chỉ 10 box (cảnh báo yếu) | 1 Pedestrian lơ lửng (E2, lỗi lẻ, TK-2) | không sửa | – | 7/11 (E6 7) | Release (L-NONE) |
| lo6 | L-Z: khoảng hở mặt đất Car 0,518 m, Cyclist 0,555 m (lô khác 0,05–0,14) | 4/4 box lơ lửng ~0,5 m (E2) | `--dz -0.44` (192 box) | Car 0,078 m (lô khác 0,079) | 7/11 (E6 6, E4 1) | Release |

Chi tiết: [diagnosis.json](../../ket-qua/diagnosis.json), [decision.md](../../ket-qua/decision.md), [audit_log.csv](../../ket-qua/audit_log.csv), [fix_log.csv](../../ket-qua/fix_log.csv), [batch_report.json](../../ket-qua/batch_report.json) và [batch_report_sau_sua.json](../../ket-qua/batch_report_sau_sua.json) (sau sửa chỉ còn lo2 có cờ của script, đã bác bằng box mở).

## 2. Ngân sách

Kế hoạch 40 lượt: vòng 2 là 24 (4/lô), vòng 3 là 12 (2/lô xác minh sau sửa), dự phòng 4. Theo `audit_log.csv`, hiện dùng **29/40** lượt: lo1 5, lo2 4, lo3 9, lo4 6, lo5 1, lo6 4. P1 mở 21 box trên CVAT; P2 xem 4 Cyclist lo3 qua ảnh camera cục bộ và 3 Car lo4 qua biểu đồ LiDAR cục bộ (7 lượt tính vào ngân sách, chưa chấm mã lỗi), rồi mở thêm Cyclist lo3 `s05f24:p9`, pp_id 483, trên task 56 bản sửa ở vòng 3. Box này ghi E1: hướng hộp sau xoay π ngược mũi xe trên cam08. Hân xác nhận đây là lỗi lẻ còn lại sau sửa và giữ phép xoay lo3. Mẫu QC trên tệp cuối đã chấm **60/60**; #21 lo3 được Hân chốt OK kèm ghi chú xe gần che gần hết vùng chiếu, P2 không xác nhận độc lập toàn bộ box. lo4 dừng xác nhận vòng 2 ở 3 box của P1 vì 3/3 đã cùng dấu hiệu. Các thay đổi so với kế hoạch ghi ở cuối [audit_plan.md](../../ket-qua/audit_plan.md).

## 3. Script đúng và nhầm

- **Đúng:** 4 lô có cờ đều được box mở xác nhận (lo1, lo3, lo4, lo6); sau sửa cả 4 lô hết cờ.
- **Nhầm:** lo2 bị cờ L-SIZE do so với lô khác, nhưng ba tỉ lệ không đều và box mở là vật thật hoặc lỗi lẻ. Bản đầu của script còn báo L-Z ở cả 6 lô (so với đáy cố định) và L-XY ở lo2, lo6 (dùng tâm điểm Car); đã sửa. Xem [script_note.md](../../ket-qua/script_note.md).

## 4. Lỗi model và phiếu lỗi

[model_defect_report.md](../../ket-qua/model_defect_report.md); phiếu [TK-1](../../ket-qua/tickets/TK-1.md) box ma Car trên xe thu dữ liệu (32 box, 6 lô), [TK-2](../../ket-qua/tickets/TK-2.md) Pedestrian lơ lửng ở lo5, [TK-3](../../ket-qua/tickets/TK-3.md) Car ngắn hơn chuẩn ~9 % ở 4 lô.

## 5. Kết luận sau phản biện và điều nhóm bỏ sót

- **Giữ hay đổi:** giữ cả 6 quyết định Release ở `lock-d25`, không tạo `verdict_revised.json`. QC có 36/60 lỗi chính, nhưng 29 là box ma E6 có ở 5/6 lô (lo1 6/9, lo3 5/11, lo4 5/8, lo5 7/11, lo6 6/11) và 0/10 ở lo2: lỗi chung của model, có sẵn từ pre-label, phép sửa không tạo ra; không có lỗi nào theo hướng phép sửa (không E1 ở lo3 trong mẫu, không E2 ở lo6, không E7 ở lo1). Lý do đầy đủ trong `decision.md`.
- **Điều nhóm tự phát hiện muộn:** (1) box ma E6 chiếm 29/60 box QC nhưng script không có quy tắc nào bắt được, nhóm chỉ thấy khi QC; (2) xoay 180° cả class Cyclist ở lo3 làm sai box pp_id 483 vốn đúng hướng (E1 sau sửa), phép sửa cả lô không xử lý được box model đoán ngược sẵn. Coach không công bố ground truth T7 vì dùng để chấm, nên nhóm không nhận đây là đối chiếu với đáp án.
- **T1:** Coach xác nhận cho bỏ qua vì frame Day 24 và CSV v1 là phần dự phòng. [prelabel_report.md](../../ket-qua/prelabel_report.md) giữ nguyên phần chưa đo tại `lock-d25`; nhóm không điền số công sửa giả định.
- **Kiểm độc lập sau tag `submit-d25` của P2:** mở lại 4 Cyclist lo3 và 3 Car lo4 mà P1 đã ghi vòng 2 trên task gốc ở máy Phong. Ba Car lo4 có hộp gốc nhỏ trên camera, điểm LiDAR trong hộp tăng sau scale. Bốn Cyclist lo3 không thấy rõ đầu xe đích để P2 tự xác nhận E1; riêng pp_id 957, điểm chiếu lên cây/bụi, nghi box bám nền. Đây là giới hạn của lượt kiểm lại, chưa phủ định quan sát của P1 hay đổi quyết định. Theo luật một lần mở một lượt, 7 lượt sau khóa đưa tổng lên 36/40; `audit_log.csv` giữ số 29/40 tại `lock-d25`. Bổ sung này chỉ ở `main` sau tag nộp; chi tiết trong [báo cáo P2](2A202603119_NguyenThanhPhong.md).
- **Chưa kiểm:** lỗi E4/E5/E8 (script không đo), class ít box (Pedestrian, Truck, Bus), 2 box lo6 (pp_id 295, 341) còn thấp hơn mặt đất ~0,26 m sau sửa, box ngoài 50 m.
- **Giờ khóa bài:** nhóm không kịp khóa lúc 17:25 tại lớp; tag `lock-d25` đặt trước 0:00 ngày 12/12/2026, cùng hạn nộp của nhóm. Quyết định ban đầu (`diagnosis.json`) được viết lần đầu lúc 18:05 và cập nhật khi có box mở xác nhận.
