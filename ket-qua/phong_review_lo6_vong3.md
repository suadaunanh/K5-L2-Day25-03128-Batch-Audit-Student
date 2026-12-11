# Phong (P2) · Kiểm số trước khi xác minh lo6 vòng 3

`ket-qua/lo6_fixed.json` đã dịch `z` xuống đúng **0,44 m** trên cả 192 box của 6 frame; các trường khác giữ nguyên. `batch_report_sau_sua.json` cho lo6 từ `L-Z` về `L-NONE`: trung vị (đáy − mặt đất quanh box) của Car từ **+0,518** xuống **+0,078 m**, của Cyclist từ **+0,555** xuống **+0,115 m**. Đó là kết quả cả lô, chưa thay cho kiểm từng box.

Hai box Hân chọn để P2 xác minh vòng 3 có độ hở **âm** sau sửa khi đo lại bằng `ctx.ground_z` và `ctx.column_floor` của `src/batch_checks.py`:

| Frame:box | `pp_id` | Class | Đáy − mặt đất trước → sau | Đáy − điểm thấp nhất dưới box sau | Điểm trong box trước → sau |
| --- | ---: | --- | ---: | ---: | ---: |
| `s05f41:p21` | 295 | Car | +0,158 → **−0,282 m** | −0,298 m | 211 → 246 |
| `s01f56:p15` | 341 | Cyclist | +0,176 → **−0,264 m** | −0,687 m | 32 → 32 |

Các khoảng hở của **chính hai box này trước sửa** nhỏ hơn nhiều so với trung vị lo6. Sau sửa, đáy thấp hơn cả hai mốc LiDAR. Ở toàn lô sau sửa, 19/117 Car và 12/56 Cyclist có `đáy − mặt đất < −0,25 m`; phép đo mặt đất quanh box có thể bị ảnh hưởng bởi lề hoặc vật gần đó, nên chưa thể kết luận các box này bị chìm chỉ từ số.

Khi xem bản đã sửa, ưu tiên **hai box trên**: view bên để xem đáy có xuyên qua mặt đường/bánh xe hay không, rồi đối chiếu ảnh camera và điểm LiDAR tại vật. Mỗi lần mở ghi `reviewer=P2`, `opened=Y` cùng kết quả thực tế vào `audit_log.csv`. Nếu box bị kéo lệch, theo `audit_plan.md` cần xem lại phép sửa trước khi giữ `lo6_fixed.json` làm file cuối; không dựa riêng vào cờ `L-NONE` của báo cáo sau sửa.

Tôi mới kiểm bằng dữ liệu và script, chưa mở hai box trên CVAT và chưa ghi kết luận `OK` hoặc mã lỗi.

## Kiểm thêm sau khi có bản sửa trên máy Phong

Task xem bản sửa trên CVAT máy Phong là **55**, job **65** (`D25-03128-lo6-fixed-P2-review`); đã nhập đủ 192 cuboid. Task **41** trên máy này thuộc bài khác. Hai ảnh Hòa gửi đều chọn `s05f41`, `pp_id=295`, nhưng không hiện task ID hoặc tọa độ z và ô Side quá nhỏ để kết luận đáy đã sửa; chưa có ảnh `pp_id=341`.

Tôi thử `dz=-0.40` trong `local/`, không thay `ket-qua/lo6_fixed.json`:

| `dz` | Trung vị đáy − mặt đất Car | Cyclist | Box 295 | Box 341 |
| ---: | ---: | ---: | ---: | ---: |
| −0,44 m (file đang có) | +0,078 m | +0,115 m | −0,282 m | −0,264 m |
| −0,40 m (thử) | +0,118 m | +0,155 m | −0,242 m | −0,224 m |

Đổi `dz` thêm 0,04 m không đủ đưa riêng hai box này về sát mốc mặt đất, nếu view bên xác nhận chúng bị chìm. Hai box Hân gợi ý xem thêm là Car `s02f34:p11`, `pp_id=929` (độ hở sau sửa **+0,048 m**) và Car `s01f43:p12`, `pp_id=857` (**+0,077 m**). Chúng gần mức trung vị; cần đối chiếu với các ca nghi bị kéo xuống trước khi quyết định giữ phép sửa cho cả lô.

Nếu box 295 hoặc 341 nhìn thực sự bị chìm, hai ứng viên cho tối đa 2 lượt dự phòng ở **frame khác** là Car `s02f34:p26`, `pp_id=868` (228 điểm trong box, độ hở mặt đất **−0,345 m**, độ hở điểm thấp nhất dưới box **−0,326 m**) và Car `s01f43:p2`, `pp_id=321` (111 điểm, **−0,281 / −0,291 m**). Chỉ mở khi P3 xác nhận còn lượt dự phòng. Các con số dùng để chọn box, chưa phải kết luận lỗi.
