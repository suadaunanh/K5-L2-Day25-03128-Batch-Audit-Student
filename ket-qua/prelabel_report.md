# Pre-label có tiết kiệm công không · Nhóm 03128

**Nhóm chưa thực hiện T1.** Nhóm chưa có frame Day 24 và bản CSV Day 24 v1 do Coach chỉ định, nên chưa chạy pre-label PointPillars trên frame đó, chưa sửa 10 box trong CVAT và chưa chạy ba lệnh `prelabel.py cost`. Bảng dưới để trống thay vì điền số không đo.

Frame Day 24 đã đo: chưa có · bản CSV sau khi sửa: chưa có · lệnh: chưa chạy

| So sánh | Giữ nguyên | Sửa | Xóa | Thêm | Công sửa (0,3·xóa + 1·thêm + 0,5·sửa) |
|---|---:|---:|---:|---:|---:|
| pre-label → bản bạn sửa | – | – | – | – | – |
| pre-label → Day 24 v1 | – | – | – | – | – |
| bản bạn sửa → Day 24 v1 | – | – | – | – | – |

Không mở box nào của 6 lô hôm nay cho T1, nên T1 không dùng lượt nào trong ngân sách 40.

Thay cho số đo T1, các bằng chứng về độ tin cậy của pre-label hôm nay nằm ở: [qc.csv](qc.csv) (29/60 box QC là box ma E6 trên tệp cuối), [model_defect_report.md](model_defect_report.md) và phiếu [TK-1](tickets/TK-1.md), [TK-4](tickets/TK-4.md).
