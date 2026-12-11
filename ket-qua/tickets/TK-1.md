# TK-1 · Box Car "ma" nằm ngay trên cảm biến (xe thu dữ liệu)

- **Mã:** TK-1
- **Batch:** lo1, lo2, lo3, lo4, lo5, lo6 (cả 6 lô)
- **Mức:** chinh (đáng kể)
- **Trạng thái:** mở
- **Kiểu:** E6
- **Hiện tượng:** Có 32 box Car/Truck mà tâm box cách cảm biến < 3 m (0,2–2,7 m), gần 1 box mỗi frame (36 frame). Box có cỡ một chiếc xe (vd. 3,85 × 1,63 × 1,45 m), yaw ≈ 0 hoặc ≈ π, tức trùng hướng xe thu dữ liệu.
- **Bằng chứng:** Đếm trên `prelabel.json` của 6 lô (bảng 3.1 trong `model_defect_report.md`): lo1 7 box, lo2 1 (Truck), lo3 7, lo4 5, lo5 5, lo6 7; trung vị 237–651 điểm LiDAR trong box, nhiều khả năng là điểm phản xạ từ chính xe thu dữ liệu. `audit_log.csv` dòng lo1 `s01f59:p40` (P1, vòng 2): box Car 3,85 × 1,63 m bao trùm vị trí cảm biến; điểm trong box là thân xe thu dữ liệu, không có vật nào khác → E6 xác nhận.
- **Ví dụ:** lo1 `s01f59:p40` (pp_id 233, cách cảm biến 0,5 m); lo4 `s02f27:p12` (pp_id 13, 0,3 m); lo6 `s05f41:p23` (pp_id 479, 0,3 m); lo5 `s02f33:p17` (pp_id 962, 0,4 m, pp_score 0,42).
- **Tác động:** 32/1.060 box trong 50 m (3 %), toàn bộ là Car (1 Truck). Nếu Release, tập huấn luyện có một "xe" giả ở gốc tọa độ gần như mọi frame; model học từ đó sẽ luôn đoán có xe tại vị trí cảm biến.
- **Đề nghị:** Đội model lọc điểm trong vùng thân xe thu dữ liệu (ego mask, vd. hộp ~4,5 × 2 m quanh gốc) trước khi suy luận, hoặc bỏ box có tâm < 3 m khỏi đầu ra.
- **Đã làm:** Chưa xóa box nào trong tệp sửa (lỗi lẻ của model, không làm lô thành lỗi cả lô). Đã mở 1 box (lo1 pp_id 233) xác nhận là xe thu dữ liệu. Có thể xóa 32 box này trong `lo<n>_fixed.json` ở bản nộp.
