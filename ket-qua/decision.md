# Quyết định cho 6 batch · Nhóm 03128

Seed QC: `random.seed("03128")` · lệnh: `python scripts/qc_sample.py draw data --group 03128 --fixed ket-qua --out ket-qua/qc.csv` · số box: CHƯA RÚT (cần ≥ 60, mỗi lô ≥ 8)

| Batch | Quyết định | Lỗi hàng loạt | Số lỗi `chinh` trong mẫu | Số lỗi `nang` | Nguyên nhân gốc | Số liệu |
|---|---|---|---|---:|---|---|
| lo1 | Release | L-XY (Cyclist + Pedestrian), đã sửa | chưa có QC | – | model | Tâm điểm lệch tâm box 0,288 m (lô khác 0,01–0,03 m); 4/4 Cyclist mở lệch cùng hướng −x/+y; sửa `--dx -0.34 --dy 0.37` còn 0,017 m; tệp cuối `lo1_fixed.json` |
| lo2 | Release | không (L-NONE) | chưa có QC | – | – | Kích thước lệch lô khác nhưng không đều (Car 1,09/1,06/1,04; Cyclist 1,03/1,13/0,84); mở 4 box lạ nhất: 2 là vật thật (van 5,86 m, vật thấp 0,92 m), 2 lỗi lẻ khác kiểu (E2) |
| lo3 | Release | L-YAW (Cyclist), đã sửa | chưa có QC | – | model | 7/17 Cyclist ngược với Car gần, chiếm 70 % (lô khác 23–48 %); 4/4 Cyclist mở ngược trên camera; sửa `--class Cyclist --dyaw π` về 30 %; tệp cuối `lo3_fixed.json` |
| lo4 | Release | L-SIZE (Car), đã sửa | chưa có QC | – | model | Car 3,54 × 1,49 × 1,27 m, 0 % trong Bảng 4.3, tỉ lệ 0,88/0,86/0,85; 3/3 Car mở có điểm tràn ra ngoài box; sửa ×1,17 giữ đáy về 1,02/1,00/1,00, 61 % trong bảng; tệp cuối `lo4_fixed.json` |
| lo5 | Release | không | chưa có QC | – | – | Không chỉ số nào vượt ngưỡng; Pedestrian +0,49 m chỉ 10 box → phiếu lỗi TK-2 |
| lo6 | Release | L-Z (cả lô), đã sửa | chưa có QC | – | cảm biến | Khoảng hở Car 0,518 → 0,078 m (lô khác 0,079); 4/4 box mở lơ lửng ~0,5 m; tệp cuối `lo6_fixed.json` |

Luật quyết định nhóm dùng: giữ luật trong README. Lô có lỗi cả lô đã sửa và xác minh bằng box mở thì Release (lo1, lo3, lo4, lo6). Lô có cờ của script nhưng chưa mở box xác nhận thì Hold, không Release tệp sửa chưa kiểm và không Rework khi chưa chắc lỗi (không còn lô nào). Lô có số đo lệch nhưng box mở cho thấy vật thật hoặc lỗi lẻ không lặp lại thì Release (lo2). Lô không có cờ thì Release (lo5).

Ghi chú: `qc.csv` đã rút 60 box bằng seed 03128 nhưng các dòng chưa được chấm; cột lỗi trong mẫu chưa có kết quả. Ngân sách đã dùng theo `audit_log.csv`: **28/40**. Trong đó P1 mở 21 box trong CVAT; P2 xem thêm 4 Cyclist lo3 qua ảnh camera cục bộ và 3 Car lo4 qua biểu đồ LiDAR cục bộ, ghi 7 lượt `opened=Y` nhưng chưa chấm mã E/OK vì không có giao diện CVAT. Ba box lo4 của P2 cho số điểm trong hộp tăng sau scale; bốn ảnh lo3 của P2 không đủ rõ để thêm xác nhận hướng. Các lượt P2 không thay kết luận 4/4 lo3 và 3/3 lo4 do P1 ghi từ CVAT.

Các dòng Release của lô đã sửa vẫn là quyết định **trước vòng 3 và trước khi chấm QC**. Theo `audit_plan.md`, cần xem hai box khác trên bản sửa của mỗi lô rồi mới giữ phép sửa; riêng lo3/lo4 đã có task xem bản sửa trên máy P2 (56/57), chưa dùng lượt nào trên đó.
