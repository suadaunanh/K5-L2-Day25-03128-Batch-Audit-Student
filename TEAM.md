# TEAM · Day 25

- Mã nhóm: 03128
- Lớp: 2a

Mỗi người có một mã vai `P1` … `P5`; dùng đúng mã này trong mọi nhật ký. T4 có 3 vòng, sau mỗi vòng lô chuyển sang người kế tiếp, nên mỗi lô qua 3 người. `lo1` … `lo6` trong bảng là 6 lô; số lô trong ô là lô bạn phụ trách ở vòng đó.

## Thành viên

Mỗi người một dòng. Giữ nguyên cột MSSV vì `labkit` đối chiếu cột này với tên tệp báo cáo cá nhân.

| MSSV        | Họ và tên          | Mã vai | Phần việc                                                                                                                                                       |
| ----------- | --------------------- | ------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 2A202603128 | Huỳnh Ngọc Gia Hân | P1      | Script `batch_checks.py`, `fix_lot.py`; giữ máy chung (đủ 6 lô), nhận tệp sửa và rút mẫu QC; task CVAT lo1, lo2; slide 3                           |
| 2A202603119 | Nguyen Thanh Phong    | P2      | Hướng dẫn: `audit_plan.md`, mã lỗi, luật quyết định, nguyên nhân gốc, `diagnosis.json`; task CVAT lo3, lo4; T1 `prelabel_report.md`; slide 1, 4 |
| 2A202603115 | Vu Thi Thu Huyen      | P3      | Nhật ký: `audit_log.csv`, `fix_log.csv`, ngân sách 40 lượt, `model_defect_report.md`, phiếu lỗi; task CVAT lo5; slide 2                             |
| 2A202603181 | Tran Duc Hoa          | P4      | QC: rút mẫu, `qc.csv` ≥ 60 box, `decision.md`; task CVAT lo6; nhắc giờ, đổi vòng, soát tên tệp, ghép `present.pdf`, slide 5                     |

## Chia vòng

**Nhóm 4 người**

| Vòng                       | P1       | P2       | P3       | P4       |
| --------------------------- | -------- | -------- | -------- | -------- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3, lo4 | lo5      | lo6      |
| 2 · Mở box và sửa       | lo6      | lo1, lo2 | lo3, lo4 | lo5      |
| 3 · Xác minh sau sửa     | lo5      | lo6      | lo1, lo2 | lo3, lo4 |

| Vai trò                                                                                          | Thành viên                                                               |
| ------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Phụ trách hướng dẫn: kế hoạch, mã lỗi, luật quyết định, nguyên nhân gốc           | Phong (P2)                                                                 |
| Phụ trách script: `batch_checks.py`, `fix_lot.py`                                           | Hân (P1)                                                                  |
| Phụ trách nhật ký: nhật ký mở box và sửa, ngân sách, báo cáo lỗi model, phiếu lỗi | Huyền (P3)                                                                |
| Phụ trách QC: QC ≥ 60 box, `qc.csv`, `decision.md`                                         | Hoà (P4)                                                                  |
| Thành viên thứ 5: nhắc giờ, đổi vòng, tên tệp, slide                                    | Hoà (P4) nhắc giờ, đổi vòng, tên tệp; slide chia đều, Hoà ghép |

**Máy giữ task CVAT gốc:** máy Hân: lo1, lo2 (và là máy chung, giữ đủ 6 lô) · máy Phong: lo3, lo4 · máy Huyền: lo5 · máy Hoà: lo6.

Làm lô nào thì ngồi máy giữ task của lô đó; máy chung giữ đủ 6 lô (xem [RULES](RULES.md)). Mỗi người ghi một quyết định mình đã đổi sau khi mở box, đưa vào slide 4.
