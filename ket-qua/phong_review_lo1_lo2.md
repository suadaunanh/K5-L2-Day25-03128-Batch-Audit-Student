# Phong (P2) · Nhận xét danh sách box lo1, lo2

## Cập nhật sau báo cáo T3

Danh sách dưới đây là phần kiểm số trên **giả thuyết ban đầu** của vòng 1, trước khi nhóm cập nhật quy tắc trong `src/batch_checks.py`. Không dùng danh sách này để xác nhận L-Z ở lo1 hay L-XY trên Car ở lo2: báo cáo T3 hiện gắn **L-XY cho Cyclist + Pedestrian của lo1** (72 box, véc-tơ lệch tâm dài 0,288 m) và **L-SIZE cho lo2** (Car dài/rộng/cao gấp 1,09/1,06/1,04 lần lô đối chiếu; Cyclist gấp 1,03/1,13/0,84). Quy tắc mặt đất mới không gắn L-Z cho lo1; độ lệch tâm điểm Car có thể do LiDAR chỉ thấy một mặt xe nên không còn dùng để bật L-XY cho lo2.

Hai cờ mới vẫn là **ứng viên cần kiểm trong CVAT**, chưa phải lỗi đã xác nhận. Tôi chưa mở box lo1/lo2 trên máy Hân, chưa gán mã lỗi và chưa dùng lượt `opened=Y`. Khi chọn box vòng 2, lấy cờ và số đo trong `ket-qua/batch_report.json`/`ket-qua/flags.csv` theo quy tắc mới, rồi ghi kết quả quan sát thực tế vào `audit_log.csv`.

### Box vòng 2 theo `box-nen-mo-t4.md`

Bốn Cyclist của lo1 Hân chọn đều lệch tâm điểm trong box theo hướng −x, +y. Tôi tính lại từ LiDAR và được:

| Frame:box | `pp_id` | Tâm điểm − tâm box (x; y) | Điểm trong box |
| --- | ---: | --- | ---: |
| `s01f29:p9` | 56 | (−0,393; +0,490) m | 100 |
| `s01f59:p22` | 536 | (−0,453; +0,317) m | 50 |
| `s03f21:p19` | 309 | (−0,234; +0,465) m | 35 |
| `s05f39:p16` | 99 | (−0,240; +0,322) m | 54 |

Ở lo2, bốn box Hân chọn là các ca kích thước khác nhau, không cho thấy ngay một hệ số sửa chung: Cyclist `s01f44:p6` cao **0,924 m**, Cyclist `s01f05:p3` cao **1,145 m**, Cyclist `s05f28:p3` rộng **1,367 m**, Car `s01f44:p21` dài **5,856 m**. Dữ liệu lo2 không có `pp_id` gốc; trong CVAT dùng `frame:pN` như bảng T4. Cần xem camera và đám điểm để phân biệt box sai với vật thật có kích thước khác thường. Tôi chưa mở các box này; bảng chỉ xác nhận ID và số đo.

Tôi đối chiếu các box Hân chọn với `prelabel.json` và tính lại số điểm LiDAR, độ hở đáy, độ lệch tâm điểm. Frame, class và các số đo trong danh sách của Hân khớp. **Tôi chưa mở task lo1/lo2 trên máy Hân**, nên chưa xác nhận lỗi bằng view CVAT, chưa gán E2/E7/OK và chưa dùng lượt `opened=Y` nào.

## lo1 · Cyclist nghi lệch độ cao

Trung vị `đáy box − mặt đất` của Cyclist là **+0,209 m** trên 67 box đo được; trung vị năm lô còn lại là **+0,116 m**. Mốc VF cho độ lệch đáy **+0,377 m**, nhưng chỉ số mặt đất tại chỗ chưa vượt ngưỡng **0,25 m** đã ghi trong kế hoạch. Hai box Hân chọn đều cao hơn trung vị của chính lo1, nên nếu cả hai nhìn như bị nổi cũng chưa đủ để kết luận cả class bị nâng.

| Thứ tự xem | Frame:box | `pp_id` | Đáy − ground | Điểm trong box | Cần kiểm trên CVAT |
| --- | --- | ---: | ---: | ---: | --- |
| 1 | `s01f29:p37` | 339 | +0,491 m | 434 | View bên: đáy box so với mặt đường ngay dưới bánh xe. |
| 2 | `s05f39:p24` | 658 | +0,416 m | 211 | Xem cùng dấu hiệu ở frame khác; phân biệt lề cao với box nổi. |
| Nếu hai box trên cùng sai | `s03f21:p26` | 525 | +0,197 m | 64 | Box gần trung vị lo1, ở frame thứ ba; dùng để kiểm lỗi có lặp hay chỉ nằm ở các ca cực trị. |

Box dự phòng `s05f39:p38` trong danh sách Hân là **Pedestrian**: tâm điểm lệch ngang **0,431 m** trên 40 điểm. Đây là nghi vấn L-XY riêng, **không** tính là box xác nhận L-Z của Cyclist. Chỉ mở nếu còn lý do và lượt soi cho nghi vấn đó.

## lo2 · Car nghi lệch ngang

Trung vị `x của điểm trong box − x tâm box` là **−0,461 m** trên 61 Car; các lô khác xấp xỉ **−0,07 m**. Đây là dấu hiệu chọn box để xem, chưa phải khoảng dịch cần áp cho cả lô: LiDAR có thể chỉ nhìn rõ một mặt của xe, làm tâm các điểm lệch khỏi tâm vật thật.

| Thứ tự xem | Frame:box | Tâm box `(x; y)` m | `dx` | Điểm trong box | Cần kiểm trên CVAT |
| --- | --- | --- | ---: | ---: | --- |
| 1 | `s04f12:p9` | `(6,158; −5,331)` | −0,493 m | 1.860 | Gần trung vị lô; xem box có ôm thân xe trong top view không. |
| 2 | `s03f33:p4` | `(2,201; −4,034)` | −0,461 m | 3.786 | Box gần trung vị ở frame khác, để kiểm cùng hướng lệch. |
| Nếu hai box trên cùng sai | `s02f22:p4` | `(15,698; −1,387)` | −1,925 m | 389 | Ca cực trị Hân chọn; kiểm xem che khuất hoặc điểm ở một phía có làm số đo lớn bất thường không. |
| Đối chứng nếu còn lượt | `s01f05:p14` | `(−3,417; 4,039)` | +0,134 m | 2.577 | Có `dx` ngược dấu; xem box này có thật sự cân tâm hơn không. |

Trong `prelabel.json` của lo2, **145/145 box không có `pp_id`**. Chuỗi `s04f12:p9` trong bảng của Hân là `frame:box_id` theo thứ tự JSON, không phải giá trị thuộc tính `pp_id`. Nếu task CVAT giữ nguyên nhãn đã nhập, tìm bằng frame, class Car và tọa độ tâm ở bảng trên.

Huyền chưa ghi lượt mở cho danh sách này nhé; hiện tôi mới kiểm bằng số. Sau khi xem trên máy Hân, tôi sẽ gửi từng `frame:box_id`, mã lỗi hoặc `OK`, mức lỗi nếu có và điều nhìn thấy. Box đã mở thì ghi `reviewer=P2`, `opened=Y`; mở lại cùng box vẫn tính thêm một lượt.
