# Báo cáo cá nhân · Day 25 — Batch Audit

- **Họ và tên:** Trần Đức Hòa
- **MSSV:** 2A202603181
- **Lớp:** L2A
- **Nhóm:** 03128
- **Mã vai:** P4 — QC và quyết định nghiệm thu
- **Repository:** https://github.com/suadaunanh/K5-L2-Day25-03128-Batch-Audit-Student

## 1. Mục tiêu và phần việc được giao

Kiểm định chất lượng pre-label cuboid 3D, phân biệt lỗi hệ thống của lô với lỗi riêng lẻ của model, đánh giá chất lượng sau phép sửa và đưa ra quyết định Release / Hold / Rework dựa trên bằng chứng.

Theo `TEAM.md`, tôi phụ trách tạo task CVAT lo6, điều phối QC, tổng hợp `qc.csv`, `decision.md`, theo dõi tiến độ và ghép slide. Trong T4, tôi được giao đọc báo cáo lo6 ở vòng 1, kiểm tra lo5 ở vòng 2 và xác minh lo3, lo4 ở vòng 3.

## 2. Phần việc thực tế

Tôi đã chuẩn bị và tạo task CVAT lo6 trên máy cá nhân. Tôi cũng gửi nhóm hai ảnh kiểm tra box Car `s05f41:p21` (`pp_id=295`) để hỗ trợ đối chiếu sau phép sửa Z. Theo ghi chú của P2, ảnh chưa thể hiện task ID hoặc tọa độ z, góc Side quá nhỏ để kết luận chắc chắn về đáy box; vì vậy đây chỉ là minh chứng hỗ trợ, chưa phải kết quả QC hợp lệ.

Tại thời điểm nhóm khóa bài, nhật ký `audit_log.csv`, `fix_log.csv` và `qc.csv` chưa có dòng mang mã P4. Các đầu ra QC, quyết định và slide được P1, P2 hoàn thành. Tôi không tính các lượt kiểm tra hoặc phép sửa của thành viên khác là thành tích cá nhân. Phần dưới là tự đối chiếu kết quả nhóm để rút kinh nghiệm và hoàn thành báo cáo cá nhân.

## 3. Phiếu cá nhân — T1 và T4

| Phần | Kết luận của tôi khi tự đối chiếu | Dấu hiệu / bằng chứng | Cần xem thêm gì, làm gì tiếp |
|---|---|---|---|
| T1 · Frame đo mốc đối chiếu | Chưa có kết quả baseline | Nhóm thiếu frame và CSV Day 24 v1 được chỉ định | Bổ sung dữ liệu và chạy phép đo chi phí sửa nếu được phép |
| Vòng 1 · lo6 | L-Z, lỗi độ cao có tính hệ thống | Khoảng hở đáy Car trung vị 0,518 m; Cyclist 0,555 m; P1 xác nhận 4/4 box được mở có dấu hiệu lơ lửng | Đối chiếu bản sửa `dz=-0.44 m` và các box ở nhiều frame |
| Vòng 2 · lo5 | L-NONE ở cấp lô; vẫn có lỗi lẻ | Nhóm ghi nhận Pedestrian `pp_id=124` bị lơ lửng; nhóm mẫu Pedestrian chỉ có 10 box | Theo dõi TK-2, không dịch cả lô chỉ vì một ca lỗi; chưa có nhật ký kiểm chứng cá nhân |
| Vòng 3 · lo3, lo4 | Phép sửa của nhóm cải thiện chỉ số chung | lo3 xoay Cyclist 180°; lo4 tăng ba chiều Car 17%, giữ đáy; tỷ lệ Car trong Bảng 4.3 tăng từ 0% lên 61% | Kiểm tra các box khác sau sửa; chưa có dòng xác minh P4 trong audit log |
| Một cảnh báo script có thể gây nhầm | Kích thước bất thường không đồng nghĩa lỗi nhãn | Theo nhật ký P1, lo2 có Car dài 5,86 m nhưng điểm LiDAR phủ theo chiều dài xe thật | Xem hình học và camera trước khi áp dụng scale hàng loạt |
| Một box cần xem kỹ trước khi giữ hoặc sửa | Chưa có ca cá nhân được xác nhận phải sửa | Box lo6 `pp_id=295`: độ hở đo được sau sửa là -0,282 m; ảnh tôi gửi chưa đủ để chốt | Kiểm tra Side View rõ hơn và đối chiếu mặt đất, bánh xe; không tự gán mã lỗi khi thiếu bằng chứng |

## 4. Phân tích trọng tâm — lo6

Theo `fix_log.csv` và ghi chú review của P2, nhóm áp dụng `dz=-0.44` cho 192 box thuộc 6 frame. Các trường hình học khác được giữ nguyên.

| Chỉ số | Trước sửa | Sau sửa |
|---|---:|---:|
| Khoảng hở đáy Car (trung vị) | 0,518 m | 0,078 m |
| Khoảng hở đáy Cyclist (trung vị) | 0,555 m | 0,115 m |
| Tỷ lệ cảnh báo E2 ở Car theo script | 71% | 28% |
| Cờ lỗi hệ thống | L-Z | L-NONE |

Khoảng hở trung vị của Car giảm khoảng 84,9%, gần mức tham chiếu 0,079 m của các lô khác. Đây là dấu hiệu phép dịch Z cải thiện sai lệch chung.

Tuy nhiên, trường hợp `pp_id=295` có khoảng hở từ +0,158 m xuống -0,282 m, trong khi số điểm trong box tăng từ 211 lên 246. Box Cyclist `pp_id=341` cũng có khoảng hở âm sau sửa. Chỉ số toàn lô tốt hơn không đảm bảo mọi box đều tốt hơn; mặt đất ước lượng cũng có thể sai do lề đường hoặc vật lân cận. Cần kiểm tra trực quan trước khi kết luận các box này bị chìm. Tôi chưa có đủ bằng chứng để đề xuất hoàn tác phép sửa của nhóm.

## 5. Kết quả QC và quyết định của nhóm

Số liệu dưới đây là kết quả chung do P1 và P2 đánh giá, không phải 60 box do cá nhân tôi chấm.

| Lô | Lỗi hệ thống | QC | OK | Lỗi chính | Lỗi nặng | Quyết định nhóm |
|---|---|---:|---:|---:|---:|---|
| lo1 | L-XY, đã sửa | 9 | 2 | 7 | 0 | Release |
| lo2 | L-NONE | 10 | 8 | 2 | 0 | Release |
| lo3 | L-YAW, đã sửa | 11 | 3 | 8 | 0 | Release |
| lo4 | L-SIZE, đã sửa | 8 | 3 | 5 | 0 | Release |
| lo5 | L-NONE | 11 | 4 | 7 | 0 | Release |
| lo6 | L-Z, đã sửa | 11 | 4 | 7 | 0 | Release |
| **Tổng** | **4 lô đã sửa** | **60** | **24** | **36** | **0** | **6 Release** |

Tỷ lệ OK trong mẫu là 40%; 29/60 box (48,3%) là E6 — box ma. Nhóm giữ quyết định Release vì các lỗi hệ thống riêng của lô đã được xử lý và E6 được ghi nhận là vấn đề chung của model. Tôi hiểu rằng Release theo phạm vi bài audit không đồng nghĩa bộ dữ liệu đã sạch hoặc đạt chất lượng triển khai thực tế. Cần xử lý các lỗi model trong những vòng QC tiếp theo, đặc biệt là false positive.

## 6. Điều tự đối chiếu và bài học

Sau khi đọc hồ sơ nhóm, điều tôi còn phân vân là việc áp dụng cùng một độ dịch Z cho tất cả box lo6. Dù trung vị giảm đáng kể, một số box vốn có độ hở nhỏ có thể bị kéo xuống quá mức. Nếu có bằng chứng trực quan xác nhận, cần đánh giá mức độ phổ biến của lỗi mới trước khi quyết định giữ, điều chỉnh phạm vi hoặc hoàn tác phép sửa.

Tôi cũng rút kinh nghiệm về việc ghi nhật ký ngay khi mở box, lưu đúng mã vai, xác định phiên bản dữ liệu và bàn giao bằng chứng đủ rõ. Việc thiếu dòng P4 trong nhật ký khiến đóng góp cá nhân khó được xác minh. Ở lần thực hiện tiếp theo, tôi cần chủ động hoàn thành và bàn giao phần QC được giao đúng thời điểm.

## 7. Exit ticket

### Câu 1. Lỗi cả lô khác lỗi một box như thế nào?

Lỗi cả lô là sai lệch có tính hệ thống, lặp trên nhiều đối tượng hoặc frame và có thể xử lý bằng một phép biến đổi chung đã được kiểm chứng. Lỗi một box chỉ ảnh hưởng cục bộ và không đủ cơ sở để sửa hàng loạt.

Ví dụ lo6 có L-Z: khoảng hở đáy Car trung vị là 0,518 m, so với mức tham chiếu 0,079 m. P1 mở 4 box và cả 4 có dấu hiệu lơ lửng. Sự khác biệt liên lô và bằng chứng trực quan hỗ trợ kết luận lỗi hệ thống. Ngược lại, Pedestrian `pp_id=124` của lo5 được ghi nhận là lỗi lẻ E2, chưa đủ căn cứ để dịch cả lo5.

### Câu 2. Sau một phép sửa, bằng chứng nào cho phép giữ hoặc hoàn tác?

Cần so sánh chỉ số trước/sau, đối chiếu với lô tham chiếu và mở ít nhất hai box khác với các box dùng để xác nhận lỗi ban đầu. Phải kiểm tra cả lỗi mục tiêu và lỗi mới do phép sửa gây ra.

Ví dụ lo6: dịch z xuống 0,44 m làm khoảng hở đáy Car trung vị giảm từ 0,518 m xuống 0,078 m, gần mức tham chiếu 0,079 m. Có thể dùng `pp_id=295` và `pp_id=341` để kiểm tra các trường hợp nghi bị kéo xuống quá mức, kết hợp Side View, điểm LiDAR và camera. Nếu phép sửa gây sai lệch hệ thống mới, cần điều chỉnh hoặc hoàn tác; nếu cải thiện chung và các lỗi còn lại chỉ là lỗi lẻ, có thể giữ phép sửa với ghi chú phù hợp. Hiện ảnh cá nhân của tôi chưa đủ để chốt hai trường hợp này.

### Câu 3. Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC thì xử lý thế nào?

Kiểm tra đủ cả 7 box, chọn **Hold** vì chưa đạt tối thiểu 8 box QC cho mỗi lô. Ghi số mẫu thực tế và lý do thiếu vào `decision.md`, đồng thời ghi `qc_shortfall` và nguyên nhân gốc phù hợp trong `diagnosis.json`. Không lấy trùng mẫu hoặc bổ sung box ngoài điều kiện quy định chỉ để đủ số lượng.

## 8. Minh chứng và tài liệu đối chiếu

- [Phân công nhóm](../../TEAM.md)
- [Báo cáo T1](../../ket-qua/prelabel_report.md)
- [Nhật ký audit](../../ket-qua/audit_log.csv)
- [Nhật ký sửa](../../ket-qua/fix_log.csv)
- [Ghi chú đối chiếu lo6 và ảnh P4 gửi](../../ket-qua/phong_review_lo6_vong3.md)
- [Kết quả QC](../../ket-qua/qc.csv)
- [Quyết định nhóm](../../ket-qua/decision.md)
- [Diagnosis](../../ket-qua/diagnosis.json)
- [Bản sửa lo6](../../ket-qua/lo6_fixed.json)

*Báo cáo bổ sung sau khi đối chiếu hồ sơ nhóm; không thay thế nhật ký thực nghiệm hoặc ghi nhận trước thời điểm khóa bài.*
