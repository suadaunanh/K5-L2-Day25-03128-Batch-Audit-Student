# TK-4 · Box ma trên hàng cây, hàng rào, lan can (5/6 lô)

- **Mã:** TK-4
- **Batch:** lo1, lo3, lo4, lo5, lo6 (không thấy ở lo2)
- **Mức:** chinh (đáng kể)
- **Trạng thái:** mở
- **Kiểu:** E6
- **Hiện tượng:** Trong mẫu QC trên tệp cuối, 29/60 box đã chấm là box ma: box Car hoặc Cyclist đặt lên hàng cây, bụi cây, hàng rào, lan can, bảng biển hoặc mặt tiền tòa nhà, không có xe tương ứng trên camera. Tỉ lệ theo lô: lo1 6/9, lo3 5/11, lo4 5/8, lo5 7/11, lo6 6/11; lo2 0/10. QC #21 lo3 do Hân chốt OK kèm ghi chú bị che khuất.
- **Bằng chứng:** `qc.csv`, các dòng `code=E6` (P1 xem lo1, lo5, lo6; P2 xem lo3, lo4 trên task bản sửa 56/57), mỗi dòng ghi camera và vật nhìn thấy. Box ma thường có ít điểm hoặc điểm chạy thành dải dài vượt ra ngoài box theo mép hàng cây/hàng rào.
- **Ví dụ:** lo1 `s03f21:p16` (pp_id 351, điểm thẳng hàng với hàng rào); lo3 `s03f45:p11` (pp_id 583, box Car phủ hàng rào cây, ô tô đỏ nằm ngoài box) và `s03f45:p18` (pp_id 692, 3 điểm trong bụi cây); lo4 `s04f07:p26` (pp_id 763, box Cyclist phủ lan can); lo5 `s04f13:p5` (pp_id 11, điểm trên thanh hàng rào); lo6 `s04f47:p16` (pp_id 641, dải điểm trùng hàng rào).
- **Tác động:** Nếu tỉ lệ trong mẫu đại diện cho cả lô, khoảng một nửa số box Car/Cyclist của 5 lô là box ma, phải xóa từng box. Đây là phần lớn công sửa còn lại sau khi đã sửa lỗi cả lô; Release mà không xóa sẽ đưa vật giả vào tập huấn luyện ở đúng các vùng ven đường.
- **Đề nghị:** Đội model nâng ngưỡng điểm tin cậy hoặc lọc theo hình dạng đám điểm (dải mỏng, dài, phẳng như hàng rào/lan can) trước khi xuất box; thêm mẫu âm hàng cây, hàng rào, lan can vào dữ liệu huấn luyện. Trong lô kế tiếp, kiểm riêng box có ít điểm hoặc nằm sát mép đường.
- **Đã làm:** Không xóa trong `lo<n>_fixed.json`: lỗi có ở 5/6 lô của cùng model và có sẵn từ pre-label gốc, phép sửa của nhóm không tạo ra; theo README đây là lỗi model ghi vào phiếu lỗi, không làm lô thành lỗi cả lô (lý do trong `decision.md`). Liên quan TK-1 (box ma trên xe thu dữ liệu) và điểm yếu E6 của nhóm ở Day 24 (giữ box ma pre-label trên hàng rào, hàng cây).
