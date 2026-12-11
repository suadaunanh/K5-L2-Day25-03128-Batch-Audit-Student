# Quyết định cho 6 batch · Nhóm 03128

Seed QC: `random.seed("03128")` · lệnh: `python scripts/qc_sample.py draw data --group 03128 --fixed ket-qua --out ket-qua/qc.csv` · số box: 60 rút trên tệp cuối, 60 đã chấm (P1 và P2 xem trong CVAT, `reviewer` trong `qc.csv`; #21 lo3 ghi OK kèm ghi chú: xe gần che gần hết vùng chiếu)

| Batch | Quyết định | Lỗi hàng loạt | Số lỗi `chinh` trong mẫu | Số lỗi `nang` | Nguyên nhân gốc | Số liệu |
|---|---|---|---|---:|---|---|
| lo1 | Release | L-XY (Cyclist + Pedestrian), đã sửa | 7/9 (E6 6, E4 1) | 0 | model | Tâm điểm lệch tâm box 0,288 m (lô khác 0,01–0,03 m); 4/4 Cyclist mở lệch cùng hướng −x/+y; sửa `--dx -0.34 --dy 0.37` còn 0,017 m; tệp cuối `lo1_fixed.json` |
| lo2 | Release | không (L-NONE) | 2/10 (E2 2) | 0 | – | Kích thước lệch lô khác nhưng không đều (Car 1,09/1,06/1,04; Cyclist 1,03/1,13/0,84); 4 box mở: 2 vật thật (van 5,86 m, vật thấp 0,92 m), 2 lỗi lẻ E2 khác kiểu |
| lo3 | Release | L-YAW (Cyclist), đã sửa | 8/11 (E6 5, E4 2, E3 1) | 0 | model | 7/17 Cyclist ngược với Car gần, chiếm 70 % (lô khác 23–48 %); 4/4 Cyclist mở ngược trên camera; sửa `--class Cyclist --dyaw π` về 30 %; QC #22 Cyclist đúng hướng sau sửa; tệp cuối `lo3_fixed.json` |
| lo4 | Release | L-SIZE (Car), đã sửa | 5/8 (E6 5) | 0 | model | Car 3,54 × 1,49 × 1,27 m, 0 % trong Bảng 4.3, tỉ lệ 0,88/0,86/0,85; 3/3 Car mở có điểm tràn ra ngoài box; sửa ×1,17 giữ đáy về 1,02/1,00/1,00, 61 % trong bảng; tệp cuối `lo4_fixed.json` |
| lo5 | Release | không (L-NONE) | 7/11 (E6 7) | 0 | – | Không chỉ số nào vượt ngưỡng; Pedestrian +0,49 m chỉ 10 box, 1 box mở lơ lửng → phiếu TK-2 |
| lo6 | Release | L-Z (cả lô), đã sửa | 7/11 (E6 6, E4 1) | 0 | cảm biến | Khoảng hở Car 0,518 → 0,078 m (lô khác 0,079); 4/4 box mở lơ lửng ~0,5 m; tệp cuối `lo6_fixed.json` |

Luật quyết định nhóm dùng: giữ luật trong README, có một chỗ khác gợi ý của `qc_sample.py summary`, ghi rõ dưới đây.

- Lô có lỗi cả lô đã sửa và xác nhận bằng box mở thì **Release** (lo1, lo3, lo4, lo6). Lô có số đo lệch nhưng box mở cho thấy vật thật hoặc lỗi lẻ không lặp lại thì Release (lo2). Lô không có cờ thì Release (lo5).
- **Box ma (E6) trong mẫu QC không làm lô thành lỗi cả lô.** `qc_sample.py summary` gợi ý Rework khi một mã lặp trên 30 % mẫu, và E6 lặp ở nhiều lô (29 box E6 trên 60 box đã chấm). Nhóm không theo gợi ý này vì: (1) E6 có ở 5/6 lô, cả lô đã sửa (lo1, lo3, lo4, lo6) lẫn lô không sửa (lo5), nên là điểm yếu chung của model (box Car/Cyclist trên hàng cây, hàng rào, lan can, mặt tiền), không lệch rõ so với các lô khác của cùng model; README ghi "lỗi lẻ mà model nào cũng có không làm lô hỏng; ghi vào phiếu lỗi". (2) Các box E6 có sẵn trong pre-label gốc; phép dịch, xoay, co giãn của nhóm không thêm hay bớt box nào, nên đây không phải lỗi cả lô mà phép sửa để lại. (3) lo2, lô duy nhất không có `pp_score` (nguồn pre-label khác), có 0 box E6 trong mẫu, củng cố rằng E6 đến từ model. Lỗi này ghi ở phiếu [TK-4](tickets/TK-4.md).
- Vòng 3: box QC trên tệp cuối được dùng làm box xác minh phép sửa (xem dòng "thay đổi" trong `audit_plan.md`). Box QC có vật thật không cho thấy lỗi theo hướng phép sửa: không có E1 ở lo3 (Cyclist #22 đúng hướng), không có E2 ở lo6, không có E7 ở lo1, không có E3 Car ở lo4. Lỗi khác E6 là lỗi lẻ có từ pre-label: E4 (xe hai bánh gán Car) ở lo1, lo3, lo6; E3 xe van ở lo3; E2 ở lo2 (lô không sửa). Box lo3 pp_id 483 (P2 mở ngoài QC) ngược hướng sau xoay: ghi là lỗi lẻ của model, không đổi phép sửa vì tỉ lệ Cyclist ngược của cả lô về 30 % như lô khác.

Ngân sách đã dùng theo `audit_log.csv`: **28/40** lượt `opened=Y` (P1 21 trong CVAT, P2 7). QC không tính vào ngân sách.
