# Báo cáo cá nhân Day 25 · Vũ Thị Thu Huyền

MSSV **2A202603115** · Vai **P3** · Nhóm **03128** · Lớp **2a**

## 1. Phân công

Theo [TEAM.md](../../TEAM.md), tôi được phân công:

- phụ trách nhật ký mở box và sửa: `audit_log.csv`, `fix_log.csv`;
- theo dõi ngân sách 40 lượt kiểm tra;
- tổng hợp báo cáo lỗi model và các phiếu lỗi;
- thực hiện task CVAT **lo5**;
- tham gia các vòng kiểm theo lịch: vòng 1 lo5, vòng 2 lo3–lo4, vòng 3 lo1–lo2.

## 2. Những việc đã làm

1. **Tạo và giữ task CVAT lo5.** Tôi đã tạo task `D25-03128-lo5` trên máy của mình. Lô lo5 có 6 frame và 182 box.
2. **Theo dõi hồ sơ và phân biệt phần việc cá nhân với phần việc của nhóm.** Tôi đã đối chiếu `TEAM.md`, `audit_log.csv`, `fix_log.csv`, `decision.md` và các báo cáo liên quan để không nhận nhầm lượt mở box của P1/P2 là lượt của P3.
3. **Kiểm tra tình trạng ngân sách.** Kế hoạch ban đầu là 40 lượt. Hồ sơ nhóm ghi nhận 28 lượt `opened=Y` trong `audit_log.csv` (P1: 21, P2: 7); bản tổng hợp khác có thể hiển thị 29 dòng nếu tính cả dòng chưa chuẩn hóa, vì vậy cần dùng số lượt `opened=Y` làm số liệu chính.
4. **Rà soát kết quả chẩn đoán và sửa của cả nhóm.** Tôi đã tổng hợp để báo cáo cá nhân các kết quả chung: lo1, lo3, lo4 và lo6 được xác nhận lỗi cả lô, đã sửa và Release; lo2 và lo5 không có lỗi cả lô và cũng Release.
5. **Ghi nhận các lỗi model và hồ sơ liên quan.** Hồ sơ nhóm đã có `model_defect_report.md` và các phiếu `TK-1`–`TK-3` (sau đó hồ sơ quyết định cũng ghi nhận TK-4 về E6). Tôi chỉ ghi đây là sản phẩm chung của nhóm, không tự nhận là tác giả khi không có bằng chứng phân công riêng.
6. **Nêu rõ giới hạn bằng chứng cá nhân.** Tôi đã hoàn thành bước tạo task lo5, nhưng trong `audit_log.csv` hiện **chưa có dòng nào mang reviewer=P3**. Vì vậy tôi không gán các box do P1/P2 mở cho bản thân và không tự thêm mã lỗi hoặc `opened=Y` khi chưa trực tiếp xem box.

## 3. Những việc chưa làm hoặc chưa có bằng chứng hoàn thành

- **Chưa có lượt mở box P3 được ghi trong `audit_log.csv`.** Đây là thiếu sót quan trọng nhất: chưa có bằng chứng cho thấy tôi trực tiếp mở box ở vòng 1 lo5, vòng 2 lo3–lo4 hoặc vòng 3 lo1–lo2.
- **Chưa ghi lượt kiểm và quyết định cá nhân vào nhật ký.** Do chưa có lượt P3, tôi chưa thể tự nhận các mã E, mức độ, phạm vi lỗi hoặc trạng thái sửa cho những box được người khác mở.
- **Chưa hoàn thành T1.** Nhóm chưa có frame Day 24 và CSV v1 để đo mốc đối chiếu trước/sau sửa; vì vậy tôi cũng chưa thể báo cáo công sửa theo T1.
- **Chưa trực tiếp xác minh độc lập các phép sửa.** Các kết luận về lo1, lo3, lo4 và lo6 là kết quả chung của nhóm, chủ yếu dựa trên lượt P1/P2; không nên trình bày là kết quả kiểm CVAT do tôi thực hiện.
- **Chưa hoàn tất các hạng mục kiểm tra ngoài phạm vi script:** E4/E5/E8, các class ít box (Pedestrian, Truck, Bus), box ngoài 50 m và hai box lo6 còn thấp hơn mặt đất sau sửa (`pp_id 295`, `341`) vẫn cần được xem thêm.
- **Chưa có đóng góp cá nhân được ghi nhận riêng cho slide 2 trong hồ sơ hiện có.** Phần slide và các báo cáo chung cần được đối chiếu thêm với lịch sử chỉnh sửa nếu muốn xác định người thực hiện cụ thể.

## 4. Kết quả chung cần nắm

| Lô | Kết luận nhóm | Ghi chú |
|---|---|---|
| lo1 | Release | L-XY; dịch `--dx -0.34 --dy 0.37`, lệch tâm giảm còn 0,017 m |
| lo2 | Release (L-NONE) | Cờ L-SIZE bị bác sau khi mở 4 box; có 2 lỗi lẻ E2 |
| lo3 | Release | L-YAW Cyclist; xoay `π`; vẫn còn một box lẻ ngược hướng sau sửa |
| lo4 | Release | L-SIZE Car; scale `1,17`, giữ đáy |
| lo5 | Release (L-NONE) | Không có lỗi cả lô; một Pedestrian lơ lửng là lỗi lẻ, ghi TK-2 |
| lo6 | Release | L-Z; dịch `--dz -0.44`, khoảng hở Car giảm từ 0,518 m xuống 0,078 m |

## 5. Tự đánh giá và việc cần bổ sung

Tôi đã hoàn thành phần **chuẩn bị task lo5, rà soát hồ sơ và đối chiếu tính trung thực của báo cáo cá nhân**. Tuy nhiên, phần **kiểm box trực tiếp với vai P3 và ghi nhật ký** chưa được chứng minh trong hồ sơ. Tôi không nên bổ sung hồi cứu các lượt mở hoặc mã lỗi chỉ dựa trên báo cáo của nhóm.

Nếu được bổ sung thời gian, tôi cần:

1. mở đúng các box được phân công trên task CVAT tương ứng;
2. ghi từng lượt vào `audit_log.csv` với `reviewer=P3`, `opened=Y`, mã lỗi và mức độ phù hợp;
3. ghi các thay đổi thực sự vào `fix_log.csv` nếu có;
4. hoàn thành T1 nếu có dữ liệu Day 24 và CSV v1;
5. đối chiếu lại số lượt ngân sách và thống nhất một số liệu cuối cùng trước khi khóa báo cáo.

## 6. Exit ticket

1. Chỉ kết luận lỗi cả lô khi cùng một hướng lỗi lặp lại trên nhiều box/class và đã được xác nhận bằng box mở; một box lỗi lẻ không đủ để kết luận cả lô.
2. Chỉ giữ phép sửa khi kiểm tra sau sửa cho thấy chỉ số trở về gần lô đối chiếu và không xuất hiện lỗi theo hướng của phép sửa.
3. Nếu sau sửa chỉ còn 7 box đủ điều kiện QC thì phải chọn **Hold**, ghi `qc_shortfall` trong `diagnosis.json`, nêu rõ thiếu hụt trong `decision.md` và ghi từng box đã kiểm trong `qc.csv`.
