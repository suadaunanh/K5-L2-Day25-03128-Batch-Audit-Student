# Phong (P2) · Nhận xét danh sách box lo1, lo2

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
