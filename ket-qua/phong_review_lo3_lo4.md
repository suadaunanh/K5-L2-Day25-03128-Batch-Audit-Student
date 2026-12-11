# Phong (P2) · Vòng 1: lo3, lo4

Sau khi có `box-nen-mo-t4.md`, bảng lo3 dưới đây trùng bốn `pp_id` Hân chọn cho P3 mở vòng 2. Bảng lo4 dưới đây là mẫu kiểm số gần trung vị, **khác** bốn box gần cảm biến Hân chọn cho vòng 2. Để không dùng thêm lượt soi, P3 theo `box-nen-mo-t4.md`; bảng này giữ lại cách tôi kiểm số ở vòng 1.

Tôi đối chiếu `ket-qua/batch_report.json` với box trong `data/lo3/prelabel.json` và `data/lo4/prelabel.json`. Phần dưới là danh sách chọn ở vòng 1, trước khi có kết quả T4; lúc đó tôi chưa mở box hoặc ghi mã lỗi.

## lo3 · Kiểm hướng Cyclist

Script gắn `L-YAW`: 17 Cyclist có Car gần nhất trong 8 m, 7 box lệch hướng trên 135° và 3 box lệch dưới 45°. Tỉ lệ lệch trên 135° là 7/17 = 0,412, nhưng xe đạp có thể đi ngược chiều ô tô thật. Cần xem camera để biết đầu xe và hướng di chuyển trước khi kết luận box bị quay ngược.

| Thứ tự | Frame:box | `pp_id` | Lệch yaw với Car gần nhất | Điểm trong box | Xem trên CVAT |
| --- | --- | ---: | ---: | ---: | --- |
| 1 | `s01f33:p23` | 802 | 153,6° với Car `p7` | 126 | Ảnh camera: hướng đầu xe đạp và Car có thật sự cùng chiều không. |
| 2 | `s03f45:p3` | 957 | 175,7° với Car `p39` | 74 | Xem trường hợp gần 180° ở frame khác. |
| 3 | `s03f14:p25` | 787 | 177,3° với Car `p4` | 75 | Kiểm lại với camera; Car cách 6,69 m nên quan hệ cùng chiều có thể không đúng. |
| 4 | `s05f24:p26` | 326 | 170,5° với Car `p18` | 28 | Xem ở frame thứ tư nếu các box trước cùng có dấu hiệu quay ngược. |

Chỉ áp phép quay cho cả class khi ảnh camera xác nhận hướng sai lặp lại theo kế hoạch. Sau sửa, dùng **hai box khác** các box trong bảng để kiểm vòng 3.

## lo4 · Kiểm kích thước Car

Script gắn `L-SIZE`: 135 Car trong 50 m có trung vị dài × rộng × cao **3,540 × 1,486 × 1,274 m**, thấp hơn trung vị năm lô khác theo tỉ lệ **0,877 / 0,855 / 0,852**. Không box Car nào nằm trọn Bảng 4.3. Khoảng hở đáy với mặt đất là **0,091 m**, nên nếu cần co giãn thì phải giữ đáy box.

| Thứ tự | Frame:box | `pp_id` | Dài × rộng × cao (m) | Điểm trong box | Xem trên CVAT |
| --- | --- | ---: | --- | ---: | --- |
| 1 | `s02f27:p9` | 324 | 3,537 × 1,492 × 1,262 | 376 | Top và side view: các mặt box có cắt vào thân xe không. |
| 2 | `s04f07:p13` | 725 | 3,580 × 1,478 × 1,313 | 119 | Kiểm dấu hiệu tương tự ở frame khác. |
| 3 | `s04f27:p13` | 447 | 3,586 × 1,483 × 1,274 | 72 | Kiểm đủ ba chiều, nhất là chiều cao. |
| 4 | `s05f09:p9` | 257 | 3,663 × 1,498 × 1,300 | 291 | Kiểm ở frame thứ tư nếu dấu hiệu co nhỏ lặp lại. |

Bốn box trên gần trung vị kích thước lô và có điểm LiDAR trong box; chúng không phải các ca cực trị. Phép thử `--class Car --scale-l 1.17 --scale-w 1.17 --scale-h 1.17 --keep-base` trong `script_note.md` chỉ là mô phỏng trên số đo. Giữ hoặc bỏ phép sửa phải dựa vào box đã mở và hai box khác để xác minh sau sửa.

## Vòng 2 · Kiểm độc lập sau khi P1 đã sửa hai lô

P1 đã ghi 4 Cyclist lo3 có hướng box ngược đầu xe trên camera và 3 Car lo4 có điểm tràn khỏi hộp gốc trong `audit_log.csv`, rồi tạo `lo3_fixed.json` và `lo4_fixed.json`. Tôi chọn **box khác** để kiểm thêm. Trình duyệt CVAT của phiên này không kết nối được, nên tôi xem ảnh camera và biểu đồ top/side/front từ **dữ liệu gốc cục bộ**, không ghi là đã xem trên giao diện CVAT. Bảy lượt xem này đã ghi `reviewer=P2`, `opened=Y` trong `audit_log.csv` và để mã lỗi trống vì chưa đủ bằng chứng trực tiếp để chấm.

| Lô | Frame:box | `pp_id` | Quan sát P2 | Kết luận từ lượt này |
| --- | --- | ---: | --- | --- |
| lo3 | `s01f33:p6` | 882 | Camera cam05: vật ở vị trí chiếu không đủ rõ để thấy đầu xe. | Chưa xác nhận E1. |
| lo3 | `s03f14:p17` | 101 | Camera cam01/cam03: vật nhỏ, xa; chưa đọc được hướng đầu xe. | Chưa xác nhận E1. |
| lo3 | `s03f45:p29` | 418 | Camera cam07/cam01: vị trí gần rìa ảnh hoặc lan can; đầu xe không rõ. | Chưa xác nhận E1. |
| lo3 | `s05f12:p4` | 739 | Camera cam06: hướng yaw gốc chiếu sang phải, nhưng vật ở xa và không xác định chắc xe tương ứng trong ảnh. | Chưa xác nhận E1. |
| lo4 | `s02f27:p9` | 324 | Điểm trong box gốc 376, sau scale 1,17 là 751; plot cho thấy điểm vượt mặt hộp gốc. | Ủng hộ nghi vấn box nhỏ; chưa chấm E3 từ CVAT. |
| lo4 | `s04f07:p13` | 725 | Điểm trong box gốc 119, sau scale là 239; điểm ở ngoài mặt hộp gốc. | Ủng hộ nghi vấn box nhỏ; chưa chấm E3 từ CVAT. |
| lo4 | `s05f09:p9` | 257 | Điểm trong box gốc 291, sau scale là 1114; điểm vượt mặt hộp gốc. | Ủng hộ nghi vấn box nhỏ; cần phân biệt điểm xe với nền/vật gần. |

Kết quả P2 không bác bỏ ba xác nhận CVAT của P1 ở lo4 và cũng không bổ sung xác nhận camera cho lo3. Chưa có lý do mới để đổi loại lỗi hoặc phép sửa chỉ từ bảy lượt này. Quyết định Release đang ghi trong `decision.md` và `diagnosis.json` vẫn cần hai box **khác** trên bản đã sửa ở vòng 3 theo `audit_plan.md`.

`box-nen-mo-t4.md` đang để `s05f12`, `pp_id=739` cho vòng 3 lo3. Box này đã nằm trong lượt P2 vòng 2 ở trên, nên **không dùng lại làm một trong hai box xác minh khác**. Ứng viên thay thế để P4/Hân xem trên bản sau sửa: Cyclist `s05f24:p9`, `pp_id=483` (297 điểm LiDAR, camera cam08 thấy ở khoảng 12,7 m); chưa mở box này và chưa trừ lượt. Danh sách vòng 3 cần cập nhật trước khi dùng.

Trên CVAT máy Phong, task **53/54** giữ pre-label gốc. Để xem **bản đã sửa**, tôi tạo task xem riêng: lo3 task **56**, job **66** (183 cuboid) và lo4 task **57**, job **67** (170 cuboid). Chưa mở box trên hai task này; việc tạo task không tính lượt soi.
