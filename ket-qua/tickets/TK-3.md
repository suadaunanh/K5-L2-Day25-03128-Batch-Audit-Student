# TK-3 · Car bị đoán ngắn và hẹp hơn nhãn chuẩn (4 lô)

- **Mã:** TK-3
- **Batch:** lo1, lo3, lo5, lo6 (lo4 có lỗi riêng L-SIZE, lo2 khác nguồn)
- **Mức:** nhe (nhỏ)
- **Trạng thái:** mở
- **Kiểu:** E3
- **Hiện tượng:** Car ở 4 lô có chiều dài trung vị 3,99–4,12 m, bằng 0,90–0,93 lần Car VF điển hình 4,42 m; chiều rộng 1,72–1,74 m sát cận dưới 1,7 m của Bảng 4.3, nên chỉ 53–69 % box nằm trọn trong bảng.
- **Bằng chứng:** `batch_report.json` theo class Car: lo1 4,04 × 1,73 × 1,49 m (57 % trong bảng), lo3 4,02 × 1,74 × 1,50 (61 %), lo5 4,12 × 1,74 × 1,50 (69 %), lo6 3,99 × 1,72 × 1,50 (53 %); bảng 3.3 trong `model_defect_report.md`. Lặp đều ở 4 lô nên là sai lệch chung của model, không phải lỗi một lô. `audit_log.csv` dòng <ĐIỀN box Car đã mở>: mặt trước/sau box so với đám điểm.
- **Ví dụ:** <ĐIỀN frame:box của 1 Car đã mở, vd. một box trong 4 box lo6 đã mở: `s02f34:p7` (pp_id 253)>.
- **Tác động:** Khoảng 530 Car ở 4 lô; 31–47 % ra ngoài Bảng 4.3. Box ngắn hơn xe thật ~0,3–0,4 m làm IoU với nhãn chuẩn giảm và ước lượng khoảng cách đầu/đuôi xe sai.
- **Đề nghị:** Đội model hiệu chỉnh anchor/prior kích thước Car theo thống kê nhãn VF (4,42 × 1,80 × 1,55 m), hoặc thêm hậu xử lý kéo chiều dài về phía đám điểm khi xe bị che một phần.
- **Đã làm:** Không sửa (dưới ngưỡng lỗi cả lô, lệch < 10 % và đều ở mọi lô); các lô vẫn Release. lo4 được xử lý riêng bằng L-SIZE (Car ×1,17).
