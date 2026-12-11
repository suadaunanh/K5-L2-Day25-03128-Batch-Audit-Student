# Báo cáo lỗi model · Nhóm 03128

## 1. Tóm tắt

Trong 6 lô (1.060 box trong bán kính 50 m), script và box mở xác nhận lỗi cả lô ở **lo1** (L-XY: tâm box Cyclist + Pedestrian lệch 0,29 m, 4/4 box mở lệch cùng hướng) và **lo6** (L-Z: cả lô bị nâng ~0,5 m, 4/4 box mở lơ lửng). Hai lô đã sửa (`--dx -0.34 --dy 0.37`, `--dz -0.44`) và Release. Script còn báo **lo3** (L-YAW: 70 % Cyclist ngược với Car gần) và **lo4** (L-SIZE: Car co còn 0,86 lần, 0 % trong Bảng 4.3); hai lô này đang Hold chờ box mở xác nhận. lo2 có kích thước lệch nhưng 4 box mở là vật thật hoặc lỗi lẻ, nên L-NONE; lo5 không có lỗi cả lô. Ngoài lỗi của từng lô, model có 3 điểm yếu lặp ở nhiều lô: box ma ngay trên xe thu dữ liệu (TK-1), Pedestrian lơ lửng (TK-2), Car ngắn hơn nhãn chuẩn khoảng 9 % (TK-3).

## 2. Lỗi theo class × khoảng cách × batch

Tính trên pre-label gốc (đầu ra model, trước khi nhóm sửa). Mỗi ô: số box, rồi tỉ lệ box có cờ tự động (bỏ cờ 0 %). E2 = đáy lệch mặt đất quanh box > 0,3 m; E3 = kích thước ngoài Bảng 4.3 nới 15 %; E6 = dưới 5 điểm LiDAR trong box. Đây là cờ để chọn box mở, chưa phải lỗi đã xác nhận.

| Batch | Class | < 15 m | 15–30 m | 30–50 m | Nguồn số |
|---|---|---|---|---|---|
| lo1 | Car | n=29, E2 31%, E6 7% | n=55, E2 33%, E3 2%, E6 11% | n=57, E2 40%, E6 7% | `flags.csv` (pre-label gốc) |
| lo1 | Cyclist | n=9, E2 78% | n=35, E2 60%, E6 6% | n=25, E2 28%, E6 8% | `flags.csv` (pre-label gốc) |
| lo1 | Pedestrian | n=1 | n=3, E2 67%, E3 33%, E6 33% | n=5, E2 60%, E6 20% | `flags.csv` (pre-label gốc) |
| lo2 | Car | n=17, E2 6% | n=17, E2 18% | n=27, E2 11%, E3 4% | `flags.csv` (pre-label gốc) |
| lo2 | Cyclist | n=3 | n=16, E2 25%, E3 25% | n=11, E2 9%, E3 36% | `flags.csv` (pre-label gốc) |
| lo2 | Pedestrian | n=3, E2 33% | n=5 | n=5, E2 20%, E6 20% | `flags.csv` (pre-label gốc) |
| lo2 | Truck | n=3 | n=3, E2 33% | n=2 | `flags.csv` (pre-label gốc) |
| lo2 | Bus | – | – | n=2, E3 50% | `flags.csv` (pre-label gốc) |
| lo3 | Car | n=31, E2 10%, E3 3% | n=43, E2 12%, E6 5% | n=64, E2 34%, E6 3% | `flags.csv` (pre-label gốc) |
| lo3 | Cyclist | n=9, E2 44% | n=15, E2 33% | n=14, E2 43% | `flags.csv` (pre-label gốc) |
| lo3 | Pedestrian | – | n=3, E2 33% | n=4, E2 25%, E3 25% | `flags.csv` (pre-label gốc) |
| lo4 | Car | n=28, E2 36%, E3 54% | n=51, E2 27%, E3 35%, E6 8% | n=56, E2 21%, E3 27%, E6 9% | `flags.csv` (pre-label gốc) |
| lo4 | Cyclist | n=4, E2 75% | n=16, E2 62% | n=10, E2 10% | `flags.csv` (pre-label gốc) |
| lo4 | Pedestrian | – | n=2 | n=3, E2 67%, E3 33% | `flags.csv` (pre-label gốc) |
| lo5 | Car | n=29, E2 28% | n=36, E2 36%, E6 22% | n=58, E2 26%, E6 3% | `flags.csv` (pre-label gốc) |
| lo5 | Cyclist | n=4, E2 75% | n=24, E2 38% | n=21, E2 29% | `flags.csv` (pre-label gốc) |
| lo5 | Pedestrian | n=2, E2 100%, E3 50% | n=6, E2 50%, E3 17% | n=2, E2 100%, E3 50% | `flags.csv` (pre-label gốc) |
| lo6 | Car | n=32, E2 91%, E6 3% | n=51, E2 63%, E6 6% | n=45, E2 67%, E6 9% | `flags.csv` (pre-label gốc) |
| lo6 | Cyclist | n=9, E2 100% | n=31, E2 81% | n=19, E2 32% | `flags.csv` (pre-label gốc) |
| lo6 | Pedestrian | – | n=3, E2 67% | n=2, E2 100% | `flags.csv` (pre-label gốc) |
| lo1 | 7 | Car | 0,5–2,7 | 435 | `s01f59:p40` (0,5 m) |
| lo2 | 1 | Truck | 0,2–0,2 | 651 | `s05f28:p26` (0,2 m) |
| lo3 | 7 | Car | 0,6–2,0 | 237 | `s04f59:p2` (0,6 m) |
| lo4 | 5 | Car | 0,3–1,3 | 420 | `s02f27:p12` (0,3 m) |
| lo5 | 5 | Car | 0,4–1,3 | 472 | `s02f33:p17` (0,4 m) |
| lo6 | 7 | Car | 0,3–1,4 | 515 | `s05f41:p23` (0,3 m) |
| lo1 | 9 | +0,13 | 33% | +0,07 |
| lo2 | 13 | +0,17 | 15% | +0,08 |
| lo3 | 7 | +0,00 | 0% | +0,05 |
| lo4 | 5 | +0,02 | 20% | +0,09 |
| lo5 | 10 | +0,49 | 60% | +0,14 |
| lo6 | 5 | +0,87 | 80% | +0,52 |
| lo1 | 141 | 4,04 × 1,73 × 1,49 | 0,91 / 0,96 / 0,96 | 57% |
| lo2 | 61 | 4,39 × 1,83 × 1,56 | 0,99 / 1,01 / 1,01 | 51% |
| lo3 | 138 | 4,02 × 1,74 × 1,50 | 0,91 / 0,96 / 0,96 | 61% |
| lo4 | 135 | 3,54 × 1,49 × 1,27 | 0,80 / 0,83 / 0,82 | 0% |
| lo5 | 123 | 4,12 × 1,74 × 1,50 | 0,93 / 0,97 / 0,97 | 69% |
| lo6 | 128 | 3,99 × 1,72 × 1,50 | 0,90 / 0,96 / 0,96 | 53% |

Gộp 6 lô theo khoảng cách:

| Class | Cờ | < 15 m | 15–30 m | 30–50 m |
|---|---|---:|---:|---:|
| Car | E2 | 36% (166) | 34% (253) | 34% (307) |
| Car | E3 | 10% (166) | 8% (253) | 5% (307) |
| Car | E6 | 2% (166) | 9% (253) | 6% (307) |
| Cyclist | E2 | 68% (38) | 54% (137) | 27% (100) |
| Cyclist | E3 | 0% (38) | 3% (137) | 4% (100) |
| Cyclist | E6 | 0% (38) | 1% (137) | 2% (100) |
| Pedestrian | E2 | 50% (6) | 36% (22) | 52% (21) |
| Pedestrian | E3 | 17% (6) | 9% (22) | 14% (21) |
| Pedestrian | E6 | 0% (6) | 5% (22) | 10% (21) |
| Car | trung vị số điểm/box | 576 | 87 | 30 |

Số trong ngoặc là số box của ô. E2 cao ở lo6 (63–100 %) là lỗi cả lô L-Z, ở lo4 E3 Car (27–54 %) là lỗi cả lô L-SIZE. E6 Car tăng theo khoảng cách vì Car ở 30–50 m chỉ còn trung vị 30 điểm (gần: 576). E2 Cyclist dưới 15 m cao (68 %) một phần do Cyclist đứng trên vỉa hè: vòng mặt đất quanh box bắt mặt đường thấp hơn (`script_note.md`).

## 3. Nguyên nhân gốc

| Batch | Nguyên nhân (nhãn / model / cảm biến / quy trình) | Bằng chứng |
|---|---|---|
| lo1 | model | Chỉ Cyclist + Pedestrian lệch (−0,18; +0,23) m, Car và độ cao bình thường: lệch theo class, không phải lệch cả khung tọa độ. 4/4 box mở lệch cùng hướng (`audit_log.csv`) |
| lo2 | – (không lỗi cả lô) | Kích thước lệch lô khác nhưng không đều; 4 box mở: van 5,86 m và vật thấp 0,92 m là vật thật, 2 Cyclist lỗi lẻ khác kiểu (E2). Lô duy nhất có Truck/Bus và không có `pp_score` |
| lo3 | model (chờ xác nhận) | 7/17 Cyclist ngược 180° với Car gần, chỉ ở Cyclist; kích thước, độ cao, tâm bình thường. Model không phân biệt đầu–đuôi xe đạp |
| lo4 | model (chờ xác nhận) | Car 3,54 × 1,49 × 1,27 m, ba cạnh cùng co 0,85–0,88 lần, đáy box vẫn đúng mặt đất: một hệ số co chung trên đầu ra kích thước Car |
| lo5 | – (không lỗi cả lô) | Không chỉ số nào vượt ngưỡng; Pedestrian +0,49 m chỉ 10 box → TK-2 |
| lo6 | cảm biến | Mọi class và cả 6 frame cùng cao hơn mặt đất +0,43 đến +0,63 m: lệch đều theo trục z như sai hiệu chuẩn độ cao LiDAR, không theo class. 4/4 box mở lơ lửng ~0,5 m |
| cả 6 lô | model | TK-1: 32 box Car ngay trên cảm biến (0,2–2,7 m), có vài trăm điểm của thân xe thu dữ liệu; box lo1 pp_id 233 đã mở xác nhận |
| 4 lô | model | TK-3: Car dài 0,90–0,93 lần chuẩn VF 4,42 m ở lo1, lo3, lo5, lo6; lặp đều nên là prior kích thước của model |

## 4. So với Day 24

Ở Day 24 (nhóm 03181, cùng các thành viên), lỗi người gán nhiều nhất là **E6 box ma giữ lại từ pre-label** (vòng 1: 14/37 dòng audit, 13 là Car; P1 giữ 12 E6 trên 61 box ở hàng rào, hàng cây), **E8 đánh dấu bị che sai** (10 dòng vòng 1, 12 dòng vòng 2, chủ yếu Car) và **E5 thiếu box** (9 dòng vòng 1, 5 là Pedestrian).

- **Giống nhau – box ma (E6):** model hôm nay tạo box ma Car có hệ thống (32 box trên xe thu dữ liệu, TK-1); ở Day 24 luật `R_EGO` cũng từng gắn 6 box như vậy ở pre-label L3, và người gán đã giữ lại box ma của pre-label. Điểm yếu của người gán và của model cộng dồn: nếu không có cờ, box ma đi thẳng vào nhãn.
- **Giống nhau – Pedestrian là lớp yếu:** Day 24 thiếu box Pedestrian (E5); hôm nay Pedestrian của model lơ lửng (+0,49 m ở lo5, TK-2). Cả người và model đều ít mẫu và kém chắc ở lớp này.
- **Khác nhau:** lỗi người gán là lỗi lẻ, theo từng box và từng người (E8, E5); lỗi model là **lỗi hàng loạt**, cùng một hướng trên cả class hoặc cả lô (L-XY, L-Z, L-YAW, L-SIZE), nên đo được bằng trung vị và sửa được bằng một phép biến đổi. E8 (bị che) là lỗi chính của người ở Day 24 nhưng script hôm nay không đo được.

## 5. Chưa xem

- **lo3, lo4:** chưa mở box; L-YAW cần camera để biết hướng thật, L-SIZE cần đối chiếu mặt box với đám điểm. Hai lô đang Hold.
- **E4 (sai class), E5 (thiếu box), E8 (bị che):** script không đo; chỉ thấy lẻ khi mở box (lo2 có 1 Cyclist nghi sai class).
- **Pedestrian, Truck, Bus:** mỗi lô dưới 12 box nên script không kết luận lỗi cả lô; TK-2 chưa có box Pedestrian lo5 đã mở.
- **Box ngoài 50 m:** không đo.
- **Sau sửa:** lo6 còn 2 box (pp_id 295, 341) thấp hơn mặt đất ~0,26 m sau `--dz -0.44`, đang chờ view bên; QC trên tệp cuối chưa rút.
