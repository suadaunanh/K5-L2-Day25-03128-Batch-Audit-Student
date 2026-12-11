# TK-2 · Pedestrian lơ lửng trên mặt đất (lo5)

- **Mã:** TK-2
- **Batch:** lo5 (so với lo1–lo4)
- **Mức:** chinh (đáng kể)
- **Trạng thái:** mở
- **Kiểu:** E2
- **Hiện tượng:** Đáy box Pedestrian ở lo5 cao hơn mặt đất quanh box trung vị +0,49 m, 6/10 box > 0,3 m, trong khi Car cùng lô chỉ +0,14 m và Pedestrian ở lo3/lo4 là +0,00/+0,02 m.
- **Bằng chứng:** `batch_report.json`, lo5 Pedestrian: cảnh báo yếu khoảng hở mặt đất (`weak: true`, chỉ 10 box nên không bật cờ cả lô); bảng 3.2 trong `model_defect_report.md`. `audit_log.csv` dòng lo5 `s02f33:p18` (P1, vòng 2): view bên thấy box lơ lửng trên mặt đất; script đo đáy box −0,85 m so với mặt đất quanh box −1,91 m.
- **Ví dụ:** lo5 `s02f33:p18` (pp_id 124, đã mở: lơ lửng; đáy box −0,85 m, mặt đất quanh box −1,91 m); lo5 `s05f19:p7` (pp_id 885).
- **Tác động:** 6 Pedestrian ở lo5 (và xu hướng tương tự ở lo1 +0,13 m, lo2 +0,17 m). Nếu Release, chiều cao người đi bộ bị sai, ảnh hưởng ước lượng va chạm với người, nhóm dễ tổn thương nhất.
- **Đề nghị:** Đội model kiểm lại đầu dự đoán z cho Pedestrian (lớp ít mẫu, nhiều điểm thân trên); thêm ràng buộc đáy box bám mặt đất cục bộ khi hậu xử lý.
- **Đã làm:** Không sửa cả lô vì dưới 12 box, script không kết luận lỗi cả lô; lo5 Release. Box pp_id 124 đã mở xác nhận lơ lửng; chưa hạ đáy từng box (lỗi lẻ, ngoài phạm vi sửa cả lô). Có thể hạ đáy từng box trong `lo5_fixed.json` hoặc ghi lại cho đội gán nhãn.
