# Phong (P2) · Kiểm số trước khi xác minh lo6 vòng 3

`ket-qua/lo6_fixed.json` đã dịch `z` xuống đúng **0,44 m** trên cả 192 box của 6 frame; các trường khác giữ nguyên. `batch_report_sau_sua.json` cho lo6 từ `L-Z` về `L-NONE`: trung vị (đáy − mặt đất quanh box) của Car từ **+0,518** xuống **+0,078 m**, của Cyclist từ **+0,555** xuống **+0,115 m**. Đó là kết quả cả lô, chưa thay cho kiểm từng box.

Hai box Hân chọn để P2 xác minh vòng 3 có độ hở **âm** sau sửa khi đo lại bằng `ctx.ground_z` và `ctx.column_floor` của `src/batch_checks.py`:

| Frame:box | `pp_id` | Class | Đáy − mặt đất trước → sau | Đáy − điểm thấp nhất dưới box sau | Điểm trong box trước → sau |
| --- | ---: | --- | ---: | ---: | ---: |
| `s05f41:p21` | 295 | Car | +0,158 → **−0,282 m** | −0,298 m | 211 → 246 |
| `s01f56:p15` | 341 | Cyclist | +0,176 → **−0,264 m** | −0,687 m | 32 → 32 |

Các khoảng hở của **chính hai box này trước sửa** nhỏ hơn nhiều so với trung vị lo6. Sau sửa, đáy thấp hơn cả hai mốc LiDAR. Ở toàn lô sau sửa, 19/117 Car và 12/56 Cyclist có `đáy − mặt đất < −0,25 m`; phép đo mặt đất quanh box có thể bị ảnh hưởng bởi lề hoặc vật gần đó, nên chưa thể kết luận các box này bị chìm chỉ từ số.

Khi xem bản đã sửa trên máy Hoà, ưu tiên **hai box trên**: view bên để xem đáy có xuyên qua mặt đường/bánh xe hay không, rồi đối chiếu ảnh camera và điểm LiDAR tại vật. Mỗi lần mở ghi `reviewer=P2`, `opened=Y` cùng kết quả thực tế vào `audit_log.csv`. Nếu box bị kéo lệch, theo `audit_plan.md` cần xem lại phép sửa trước khi giữ `lo6_fixed.json` làm file cuối; không dựa riêng vào cờ `L-NONE` của báo cáo sau sửa.

Tôi mới kiểm bằng dữ liệu và script, chưa mở hai box trên CVAT và chưa ghi kết luận `OK` hoặc mã lỗi.
