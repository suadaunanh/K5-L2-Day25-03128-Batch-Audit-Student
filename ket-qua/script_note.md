# Ghi chú script · Day 25

`src/batch_checks.py` đo các box trong bán kính ngang 50 m, theo từng class trong từng lô. Báo cáo `batch_report.json` giữ số đo của mọi lô, kể cả lô không có cờ. `other_lot_medians` là trung vị của cùng chỉ số ở 5 lô còn lại. `peer_alerts` liệt kê chỗ một lô lệch rõ so với các lô đó. `model_wide_alerts` đánh dấu cảnh báo xuất hiện ở ≥ 4 lô; khi đó nên xem là điểm yếu của model, không phải lỗi của riêng lô nào.

Lệnh: `python src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv`

## Quy tắc và ngưỡng

Một class cần **≥ 12 box** mới được bật cờ cho cả lô. Trên 6 lô, Pedestrian chỉ có 5–13 box, Truck 8 box và Bus 2 box trong 50 m. Các class này vẫn được đo và ghi vào báo cáo; cảnh báo của chúng được đánh dấu `"weak": true` và không tự bật cờ.

| Cờ | Chỉ số và ngưỡng | Kiểm tra trên box trước khi sửa |
| --- | --- | --- |
| `L-Z` | Trung vị (đáy box − mặt đất quanh box, `ground_z`) > 0,25 m **và** trung vị (đáy box − điểm thấp nhất dưới box, `column_floor`) > 0,25 m, cùng dấu. Ngoài ra so khoảng hở mặt đất với các lô khác: lệch > 0,20 m. Đáy tham chiếu VF chỉ ghi làm bằng chứng. | View bên: đáy box so với mặt đường ngay dưới vật. |
| `L-SIZE` | Trung vị một cạnh ra ngoài Bảng 4.3. Hoặc trung vị một cạnh lệch > 8 % so với trung vị các lô khác (`size_ratio_vs_peers_*` ghi đủ 3 tỉ lệ dài/rộng/cao). Hoặc tỉ lệ box nằm trong Bảng 4.3 thấp hơn các lô khác > 0,20. | So các mặt box với đám điểm. Ba tỉ lệ bằng nhau gợi ý một hệ số co giãn chung; ba tỉ lệ khác nhau gợi ý cảnh hoặc loại xe khác. |
| `L-XY` | Véc-tơ trung vị (tâm điểm LiDAR trong box − tâm box) của **Cyclist + Pedestrian** gộp lại > 0,20 m. Car chỉ được ghi số, không bật cờ. | View từ trên xuống: đám điểm có lệch hẳn về một phía của box không. |
| `L-YAW` | Cyclist so với Car gần nhất trong 8 m: tỉ lệ lệch > 135° ≥ 0,30 **và** số lệch > 135° chiếm ≥ 60 % trong (lệch > 135° + lệch < 45°). Cần ≥ 5 Cyclist có Car gần. | Mở ảnh camera ít nhất 2 box để xem hướng thật. |

Cờ box (`flags.csv`): `E2` đáy lệch mặt đất > 0,3 m, `E3` kích thước ngoài Bảng 4.3 nới 15 %, `E6` dưới 5 điểm trong box. Các cờ này dùng để chọn box cần mở, không tự kết luận. E4, E5, E8 phải xem trong CVAT.

## Kết quả trước khi sửa (6 lô, 1.060 box trong 50 m, 516 cờ box)

| Lô | Cờ | Số đo chính | Lô khác |
| --- | --- | --- | --- |
| lo1 | **L-XY** | Cyclist + Pedestrian (72 box): tâm điểm lệch tâm box (−0,178; +0,227) m, độ lớn 0,288 m. Car: dx −0,205 m. Kích thước và mặt đất bình thường. | Độ lớn ở các lô khác 0,01–0,03 m |
| lo2 | **L-SIZE** (so với lô khác) | Car 61 box: tỉ lệ dài/rộng/cao so với lô khác 1,09 / 1,06 / 1,04. Cyclist 30 box: 1,03 / 1,13 / 0,84; chỉ 53 % trong Bảng 4.3, 33 % cao < 1,4 m. Không box nào có `pp_score`. | Cyclist ở lô khác: cao 1,67–1,83 m, 93–97 % trong Bảng 4.3 |
| lo3 | **L-YAW** | 17 Cyclist có Car gần: 7 lệch > 135°, chỉ 3 lệch < 45° (tỉ lệ 0,41; chiếm 70 %). Kích thước, mặt đất, tâm bình thường. | Ở lô khác chiếm 23–48 % (lo2 chỉ có 3 Cyclist có Car gần) |
| lo4 | **L-SIZE** | Car 135 box: 3,54 × 1,49 × 1,27 m, 0 % trong Bảng 4.3; tỉ lệ so với lô khác 0,88 / 0,86 / 0,85. Khoảng hở mặt đất của Car 0,091 m (bình thường). Cyclist bình thường. | Car ở lô khác ~4,02 × 1,73 × 1,50 m, 51–69 % trong bảng |
| lo5 | không | Chỉ có cảnh báo yếu ở Pedestrian (10 box): khoảng hở mặt đất 0,49 m, dài 0,98 m. | Không đủ box để kết luận lỗi cả lô; ghi phiếu lỗi nếu mở box xác nhận |
| lo6 | **L-Z** | Khoảng hở mặt đất: Car 0,518 m (117 box), Cyclist 0,555 m (56 box), Pedestrian 0,873 m (5 box). Đáy so với điểm thấp nhất dưới box: Car 0,337 m, Cyclist 0,256 m. | Car ở lô khác 0,049–0,143 m |

## Phép sửa thử (trong `local/try/`, chưa đưa vào `ket-qua/`)

Chạy `fix_lot.py` rồi `batch_checks.py --fixed` không tốn lượt soi. Các tham số dưới đây là số đo của script; T4 vẫn phải mở box để xác nhận trước khi đưa tệp sửa vào `ket-qua/`.

| Lô | Phép sửa thử | Sau sửa |
| --- | --- | --- |
| lo1 | `--dx -0.34 --dy 0.37` (lặp: đo → dịch → đo lại, 3 vòng) | Tâm điểm Cyclist + Pedestrian lệch còn 0,018 m; hết L-XY |
| lo3 | `--class Cyclist --dyaw 3.14159265` | Tỉ lệ ngược 0,18, chiếm 30 % (như lô khác); hết L-YAW |
| lo4 | `--class Car --scale-l 1.17 --scale-w 1.17 --scale-h 1.17 --keep-base` | Tỉ lệ so với lô khác 1,03 / 1,00 / 1,00; 61 % trong bảng; khoảng hở mặt đất giữ 0,094 m |
| lo6 | `--dz -0.44` | Khoảng hở mặt đất Car 0,078 m (lô khác 0,079 m), Cyclist 0,115 m; hết L-Z |

Áp cả 4 phép sửa cùng lúc: chỉ còn lo2 có cờ, số cờ box giảm từ 516 xuống 390.

Lý do chọn `--keep-base` cho lo4: trước khi sửa, khoảng hở mặt đất của Car ở lo4 đã bình thường (0,091 m), tức đáy box đúng và lỗi chỉ ở kích thước. Co giãn quanh tâm box sẽ hạ đáy xuống (khoảng hở còn −0,013 m), nên giữ đáy là đúng hơn.

## Chỗ script bỏ sót hoặc dễ cảnh báo nhầm

- **So với đáy tham chiếu cố định thì báo nhầm.** Bản đầu so đáy box với mốc VF và báo L-Z ở cả 6 lô: đáy Cyclist thay đổi theo địa hình, từ −1,58 m (lo5) đến −1,14 m (lo4). Đã bỏ mốc VF khỏi điều kiện bật cờ.
- **Tâm điểm của Car bị lệch tự nhiên.** LiDAR chỉ quét mặt xe hướng về cảm biến, nên ở mọi lô trung vị độ lệch của từng Car là 0,9–1,2 m. Bản đầu báo L-XY nhầm ở lo2 (Car dx −0,461 m) và lo6. Đã chuyển sang đo Cyclist + Pedestrian.
- **Vòng mặt đất bắt nhầm mặt đường khi vật đứng trên vỉa hè.** Sau khi dịch lo1, khoảng hở của Cyclist tăng lên 0,314 m và bật L-Z, trong khi đáy box sát điểm thấp nhất của chính chiếc xe (−0,08 m, giống lo5). Đã thêm điều kiện `column_floor`.
- **Độ dịch ngang bị đo thiếu.** Box lệch thì một phần điểm rơi ra ngoài box, nên lần đo đầu chỉ thấy 0,29 m trong khi độ dịch thật khoảng 0,50 m. Phải lặp đo → dịch → đo lại.
- **L-YAW chỉ thấy được quay 180°, và chỉ qua quan hệ Cyclist–Car.** Hướng trục chính của đám điểm Car khớp yaw ở mọi lô (trung vị lệch 6–9°, không có lô nào lệch 90°), nhưng cách này không phân biệt được đầu và đuôi xe. Nếu Car và Cyclist cùng bị quay ngược thì quy tắc này không thấy.
- **lo2 không tách được "cảnh khác" với "lỗi cả lô".** Ba tỉ lệ kích thước không bằng nhau, Cyclist thấp và rộng hơn, không có `pp_score`, và lo2 là lô duy nhất có Truck/Bus. Đó có thể là một nguồn pre-label hoặc một loại cảnh khác, không phải một phép co giãn chung. Cần mở box (kế hoạch dành cho lo2 thêm 1 lượt); nếu vẫn không rõ thì chọn Hold.
- **Cảnh báo dựa trên Pedestrian** (lo5, lo6) chỉ có 5–10 box: ghi phiếu lỗi, không kết luận lỗi cả lô.

## Kiểm thử

`python -m unittest discover tests`: 20 test qua. Trong đó, trên dữ liệu mô phỏng: lô Car bị nâng 0,60 m nhận L-Z và hết cờ sau `--dz -0.6`; lô Car phóng to 15 % (vẫn trong Bảng 4.3) chỉ bị bắt nhờ so với các lô khác, tỉ lệ dài 1,15; 8 Cyclist ngược với Car gần nhất nhận L-YAW.
