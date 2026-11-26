# PulseCare — Context cho Assignment 2

Tài liệu làm việc của nhóm BaKheo để phát triển phần **Task Analysis, User Scenarios và User Flows**. Các mã `T01–T10`, `S01–S06` và `F01–F06` là cách đánh số đề xuất để nối nội dung trong bài.

> **Phạm vi handoff.** File này phục vụ người viết [task2.md](task2.md) (báo cáo Task Analysis + Scenarios + Flows). Video Stakeholder Meeting #2 ([task1.md](task1.md)) do thành viên khác phụ trách, chỉ cần bàn giao cho họ scenario và flow đã chốt.

> **Bản nộp đã dựng xong (25/11/2026):** [submission/](submission/). File chính: `BaKheo_A2_TaskAnalysis_Scenarios_Flows.pdf` (33 trang). Tài liệu kèm theo trong `submission/supporting/`, empathy map đã sửa Trung → "Warn me early". Bản gộp tất cả: `BaKheo_A2_full_with_supporting_docs.pdf`. Sửa nội dung ở `submission/src/report.html` (chữ) hoặc `submission/src/flows.py` (sơ đồ), rồi chạy `python3 submission/src/build.py` để xuất lại PDF.

### Cập nhật 25/11/2026 — những gì đã thêm sau khi rà toàn bộ tài liệu

Đã đọc lại: CONTEXT, nhật ký B2 (20 lượt), báo cáo A1 (16 trang), personas, user stories, empathy map (5 map), Usability Requirements (11 trang), wireframe A0 (cả phần logic), slide L05–L09 và 2 file tham chiếu.

1. **Mô hình phân tích** — bổ sung KLM cho T02, selection rule kiểu GOMS cho T05, HTA dạng sơ đồ cho task chính, cột *As-is → To-be* (L06 · CUSTOM) và khuôn *Product* theo L06 trang 44. Xem [Mô hình phân tích dùng trong bài](#mô-hình-phân-tích-dùng-trong-bài).
2. **KLM cho thấy mốc <10 giây rất khó đạt** — wireframe A0 hiện tại ước tính ≈28 s, phương án tối ưu ≈19 s. Xem [KLM cho T02](#klm-cho-t02--kiểm-tra-mốc-dưới-10-giây).
3. **Đã chốt: T10 là đăng nhập/đổi người trên tablet dùng chung**, thay cho xuất bản giấy (xuất bản giấy chuyển thành nhánh tùy chọn trong F05). Xem [Quyết định về T10](#quyết-định-về-t10).
4. **F01 thiếu nhánh cảnh báo cho điều dưỡng** — đã bổ sung vào bảng scenario/flow.
5. **Danh sách màn hình và ký hiệu flow** — để mọi flow dùng cùng tên màn. Xem [Ký hiệu flow và danh sách màn hình](#ký-hiệu-flow-và-danh-sách-màn-hình).
6. **Dialogue analysis (L08)** — checklist rà flow; phát hiện *dangerous state* `Clear` cạnh `Save observation` trong A0. Xem [Rà flow theo L08](#rà-flow-theo-l08--dialogue-analysis).
7. **Lỗi trong tài liệu A1 nộp kèm** — Empathy map của Trung ghi SAYS "Show the whole sheet", nhưng đây là lời của Loan (#16). Người nộp task2 sửa thành "Warn me early" trước khi nộp lại.
8. **Ngôn ngữ và cấu trúc báo cáo** — báo cáo nộp viết tiếng Anh như A1. Xem [Cấu trúc báo cáo task2 đề xuất](#cấu-trúc-báo-cáo-task2-đề-xuất).

## Đề bài và đầu ra

| Phần việc | Yêu cầu trong đề |
| --- | --- |
| [Task Analysis, Scenarios & Flows](task2.md) | Phân tích **10 task tương ứng 10 chức năng**. Mỗi task có **Process** và **Product**. Dựa trên phân tích để xây dựng user scenarios và user flows. Nộp DOC, PDF hoặc TXT kèm persona, user story, empathy map và usability requirements. Sơ đồ có thể đặt trong báo cáo. Đề loại ảnh rời và mã nguồn khỏi định dạng bài nộp. |
| [Stakeholder Meeting #2](task1.md) | Dùng scenario và flow để quay video **tối đa 7 phút**, người trình bày xuất hiện xuyên suốt. Có thể cắt ghép, giữ nguyên tốc độ clip. Nộp link YouTube với quyền xem phù hợp và phần góp ý đã gửi cho nhóm được phân công review. Mỗi nhóm cử đúng một người nộp phần này. |

Hai đề cùng ghi hạn **12:00 ngày 30/11/2026**. Báo cáo Task Analysis cho phép nộp nhiều lần, còn Stakeholder Meeting #2 cho phép nộp một lần. Nhóm có thể quay khi scenario và flow đã ổn định. Việc chuẩn bị góp ý cho nhóm được phân công có thể tiến hành song song.

## Bối cảnh và phạm vi

- **Môi trường.** ICU 12 giường tại bệnh viện tuyến tỉnh, dùng tablet 10 inch, Wi‑Fi nội bộ và giao diện tiếng Anh. Điều dưỡng thao tác cạnh giường, có thể đeo găng hoặc tay còn dính gel, bị gọi đi giữa chừng và làm việc trong ca đêm ánh sáng thấp. Quy trình vệ sinh thiết bị phải phù hợp yêu cầu kiểm soát nhiễm khuẩn.
- **Dữ liệu.** Điều dưỡng đọc monitor hoặc lấy số đo thủ công rồi nhập tay. Một lượt ghi thường quy gồm năm nhóm chỉ số, với sáu ô số gồm huyết áp tâm thu, huyết áp tâm trương, nhịp tim, nhịp thở, SpO₂ và nhiệt độ. Phạm vi dừng ở ghi nhận, cảnh báo theo số đã nhập và xem lại. Kết nối trực tiếp monitor, giám sát liên tục và quyết định lâm sàng nằm ngoài phạm vi đề tài.
- **Mục tiêu.** Ưu tiên chính xác trước tốc độ. Điều dưỡng cần ghi đúng người, đúng số, đúng đơn vị và đúng giờ đo. Bác sĩ cần xem diễn tiến từ những bản ghi đã chia sẻ. Điều dưỡng trưởng cần rà toàn khoa trước khi bàn giao. IT phụ trách thiết bị, quyền truy cập và kết nối.
- **Hồ sơ giấy.** Tiếp tục ghi phiếu giấy song song. Báo cáo Assignment 1, trang 1, để mở thứ tự giấy và điện tử. Hình ở trang 2 minh họa một thứ tự. Trong flow, ghi việc hoàn thành phiếu giấy theo quy trình khoa và giữ thứ tự cụ thể là điểm cần xác nhận.

Nguồn phạm vi và bối cảnh gồm [đề tài gốc](../../CONTEXT.md), [nhật ký B2](../B2-BaKheo-nhat-ky-giang-vien.docx) và [báo cáo Assignment 1, trang 1–6](<../assignment_1/BaKheo_UIUX_Task1_4 (1).pdf>).

## Persona và nguồn bằng chứng

| Persona | Công việc và khó khăn liên quan đến Assignment 2 | Nguồn B2 trong repo |
| --- | --- | --- |
| Hương, điều dưỡng | Nhập thường quy trong ca bận. Găng và gel gây chạm hụt. Ca đêm cần ít chói và yên tĩnh. Khi bị gián đoạn, Hương cần biết đã nhập tới đâu. | #1–5 |
| Long, điều dưỡng | Xác minh bệnh nhân khi đi các giường cạnh nhau, tiếp tục ghi phiếu giấy và đo lại khi nghi ngờ số đo. | #8, #10–13 |
| Trung, bác sĩ điều trị | Đọc diễn tiến, xem bối cảnh của số đo bất thường và biết có lần đo lại hay chưa. Lo cảnh báo giả lặp lại làm giảm niềm tin vào ứng dụng. | #14–15 |
| Loan, điều dưỡng trưởng | Rà các lượt ghi của cả khoa trước bàn giao. Cần thấy thiếu sót trên một tổng quan đủ rộng và quan tâm tới cách truy vết sai sót. | #16–19 |
| Khôi, IT | Hỗ trợ kết nối và thiết bị. #20 mô tả Wi‑Fi có thể yếu và Khôi chưa có số liệu riêng của khoa. Phần quyền truy cập và chẩn đoán trạng thái đồng bộ được phát triển thêm trong persona và yêu cầu. Empathy map của Khôi có "Who is signed in?", "Manages accounts", "Who has access?" — căn cứ cho task đăng nhập/đổi người. | #6–7, #20 |

**Cách dẫn nguồn trong bài**

- Nhật ký B2 hiện có **20 lượt ngày 08/11/2026**, ghi rõ client do AI đóng vai. Báo cáo Assignment 1, trang 10–11, dẫn một nhật ký **16 lượt ngày 06/11/2026**. Khi dẫn lời hoặc tình huống, ghi ngày và số lượt theo đúng tệp đã đọc. Ví dụ, #11 trong tệp hiện có là Long kể lại nhầm giường, còn Loan nói về việc rà cả khoa ở #16.
- `R01–R15` là mã yêu cầu ở trang 10–11 của báo cáo. `US01–US12` là user story ở trang 13–14 của cùng báo cáo. `UT01–UT10` là kịch bản đánh giá trong *Usability Requirements*. Giữ mã cũ để truy vết khi phát triển bài.
- Báo cáo chính dẫn kết quả họp stakeholder trong Google Sheet. Khi dùng dữ kiện về nhiều người cùng nhập, ưu tiên chính xác và quản trị đính chính, dẫn trang báo cáo đã tổng hợp. Khi mô tả app sẽ làm gì, ghi rõ phần đó là cách nhóm chuyển nhu cầu thành thiết kế.

Tài liệu đi cùng gồm [User personas](../assignment_1/User_personas.pdf), [User stories](../assignment_1/User_stories.pdf), [Empathy map](../assignment_1/Empathy_map.pdf) và [Usability Requirements](../assignment_1/Usability_requirement.pdf).

- **Cần sửa trước khi nộp kèm:** Empathy map của Trung (trang 2) ô SAYS có "Show the whole sheet". Trong B2 câu này là của Loan (#16). Trung nói về cảnh báo sớm, biểu đồ xu hướng và lo báo động giả (#14–15). **Thay bằng "Warn me early"** — đúng ý chính của Trung ở #15 ("muốn app báo sớm khi chỉ số xấu đi"). Mối lo báo động giả đã có ở ô FEELS ("Concerned about abnormal values") nên không cần thêm. Người nộp task2 sửa file nguồn rồi xuất lại PDF.

## Quy ước dùng chung trong mọi flow

| Quy ước | Hệ quả với người dùng |
| --- | --- |
| Giường là điểm điều hướng | Khi mở hồ sơ hoặc khôi phục nhập dở, điều dưỡng kiểm tra tên, mã bệnh nhân và đợt điều trị. Nếu giường đổi người, dừng thao tác gắn bản ghi và yêu cầu kiểm tra lại. |
| Một bản ghi có ngữ cảnh | Giữ số đo, đơn vị, giờ đo, tác giả và đúng đợt điều trị. Giờ nhập và thời điểm máy chủ xác nhận là thông tin riêng. Giá trị cũ phục vụ đối chiếu. Lượt mới lấy giá trị từ lần đo hiện tại. |
| `Draft` | Lượt nhập đang dở. Khi mở lại, khôi phục dữ liệu cho đúng tác giả và bệnh nhân. Bản nháp chưa được tính vào các lượt ghi đã hoàn tất. |
| `Pending sync` | Người dùng đã hoàn tất thao tác lưu và thiết bị đã xác nhận giữ bản ghi cục bộ. Nếu kết quả gửi chưa rõ, kiểm tra hoặc gửi lại cùng định danh bản ghi. Chỉ thiết bị có thông tin về hàng đợi mới có thể khẳng định trạng thái này. |
| `Shared` | Máy chủ đã xác nhận. Người dùng có quyền trên thiết bị khác có thể xem bản ghi. Hai lượt đo độc lập vẫn giữ riêng theo giờ đo và tác giả khi một yêu cầu gửi lại được khử trùng lặp. |
| Cảnh báo và lịch sử | Cảnh báo trực quan gắn với số đo đã nhập và giờ đo cụ thể. Lịch sử giữ bối cảnh lần đo lại và cho thấy khi còn thiếu dữ liệu. Việc thấy hoặc xác nhận đã thấy cảnh báo khác với việc xử lý xong tình huống lâm sàng. |

Các màn `Ward overview`, `Record vital signs`, `Alerts` và chi tiết giường trong [prototype Assignment 0](../assignment_0/PulseCare_ICU_2.html) là điểm tham chiếu để đặt tên và nối màn. Mã demo lưu dữ liệu trên trình duyệt và hiện `Synced` cố định. Nút `Same as previous` có sẵn trong demo, còn yêu cầu Assignment 1 đặt giá trị cũ ở phần lịch sử để tránh chép vào lượt mới. Các flow dùng hành vi theo yêu cầu của bài và ghi rõ những màn hoặc trạng thái được đề xuất thêm.

**Hành vi thực tế của form nhập trong A0** (đã đọc code), dùng cho KLM và dialogue analysis:

| Thành phần | Hành vi trong A0 | Hệ quả cho task2 |
| --- | --- | --- |
| Bàn phím số | Nút cao 64 px. Ô nhập **không tự chuyển trường**, phải bấm `Next field →` | Mỗi trường thêm một lần chạm (P+B) trong KLM |
| `Same as previous` | Chép giá trị lần trước vào ô đang chọn rồi chuyển sang ô kế | Mâu thuẫn A1 (không chép số cũ). To-be: bỏ nút này |
| `Clear` | Nằm **cùng hàng, cách `Save observation` 12 px**, xóa cả 6 ô ngay, **không hỏi lại, không Undo** | Dangerous state khi đeo găng (L08 "layout matters") |
| Kiểm tra khi lưu | Báo thiếu trường, ngoài khoảng hợp lệ (vd SpO₂ 50–100), tâm thu phải lớn hơn tâm trương; con trỏ nhảy về đúng trường lỗi, giữ các trường khác | Khớp Plan 0 của T02 |
| Hộp xác nhận | Chỉ hiện khi có giá trị vượt ngưỡng: "Go back and edit / Values are correct · Save" | Nhánh bất thường của F01. Đường thường quy không có bước xác nhận |
| Sau khi lưu | Toast "Observation saved · Bed xx · n alerts raised" kèm `Undo` | Undo chỉ cho lần lưu vừa rồi |
| Trạng thái mạng | Luôn hiện `Synced · hospital Wi‑Fi` | Không dùng làm bằng chứng cho F02. Trạng thái Pending/Shared là đề xuất |

## Khung phân tích 10 task

Dùng **HTA dạng văn bản** cho cả 10 task để giữ cùng mức chi tiết. Mỗi task ghi người thực hiện, mục tiêu, điều kiện bắt đầu, dữ liệu đầu vào, các bước con, *Plan* và *Product*. *Plan* chỉ thứ tự, điều kiện, bước quay lại hoặc thời điểm gọi task khác. *Product* là kết quả quan sát được khi task kết thúc, chẳng hạn bản ghi có trạng thái rõ ràng hoặc danh sách giường cần kiểm tra. Đi xuống mức thao tác chạm khi thao tác đó ảnh hưởng tới lỗi, tốc độ hoặc khả năng dùng với găng. [L07, trang PDF 5–12 và 21–32](<../../slide/HCI-L07(en).pdf>)

### Mô hình phân tích dùng trong bài

Đề ghi "Different models can be applied". Dùng nhiều mô hình nhưng mỗi mô hình có lý do rõ:

| Mô hình | Áp dụng cho | Lý do | Nguồn slide |
| --- | --- | --- | --- |
| **Task model theo nhóm người dùng** | Mở đầu phần phân tích: điều dưỡng, bác sĩ, điều dưỡng trưởng, IT → các task của từng nhóm | L05 yêu cầu "Abstract Task Models (for each user group)" và "Task Scenarios (of key tasks)" | L05 tr. 22 |
| **HTA dạng văn bản** | Cả 10 task | Cùng mức chi tiết, có Plan | L07 tr. 21–32 |
| **HTA dạng sơ đồ** (box và plan, gạch dưới box = không phân rã tiếp) | T02, T03+T04, T08 | Các task có nhiều nhánh và quan trọng nhất | L07 tr. 23–24, 29, 34 |
| **As-is → To-be** | Process của mỗi task: cột "hiện tại với phiếu giấy" và cột "với PulseCare" | CUSTOM: nhu cầu là chênh lệch giữa hệ thống hiện tại và đề xuất. Cho thấy rõ việc ghi giấy song song | L06 tr. 29 |
| **GOMS – KLM** | T02 | Kiểm tra định lượng mốc <10 s (UT01) | L07 tr. 15–18 |
| **GOMS – selection rules** | T05 | Mô hình hóa quyết định đo lại của Long và Trung (#12–14) | L07 tr. 14, 17 |
| **Khuôn Function / Data / Usability** | Product của mỗi task | Khuôn có sẵn trong bài giảng, gắn được UT | L06 tr. 44 |

**Mẫu trình bày một task trong báo cáo (tiếng Anh):**

1. *Header*: ID, tên, actor (persona), goal, trigger/điều kiện bắt đầu, tần suất, truy vết (R/US/UT/B2).
2. *Process*: bảng As-is (paper) → To-be (app); HTA text với các Plan; sơ đồ HTA nếu là task chính; nhánh ngoại lệ.
3. *Product*:
   - bảng **Function | Data in → out | Interactive constraint | Information constraint** (theo L06 tr. 44);
   - thuộc tính task theo L07 tr. 8: tần suất, thời lượng, môi trường (găng, tối, im lặng), công cụ, kiến thức cần có, phân công người/hệ thống (ISO 13407, L05 tr. 7);
   - design implications.

Ví dụ dòng Product cho T02: *Function* = ghi một lượt sinh hiệu · *Data* = in: 6 số + giờ đo, out: bản ghi có tác giả và trạng thái · *Interactive constraint* = UT01: mỗi lượt thường quy <10,0 s, ≥95% đúng, 0 lần sai bệnh nhân · *Information constraint* = nhãn và đơn vị luôn hiện, trạng thái lưu đọc được không cần âm thanh hay màu.

| Task và chức năng | Vai trò | Process cần phân tích | Product dự kiến | Truy vết |
| --- | --- | --- | --- | --- |
| **T01 · Verify patient and encounter** | Điều dưỡng | Mở tổng quan → chọn giường → đối chiếu tên, mã và đợt điều trị → xác nhận hoặc quay lại chọn đúng hồ sơ. Nếu giường đã đổi bệnh nhân, kiểm tra danh tính lại. | Đợt điều trị được xác minh để mở lượt nhập. Nếu chưa xác minh được, lượt ghi chưa được gắn vào hồ sơ. | R01, R13 · US01 · UT06 · S01/F01 |
| **T02 · Record routine vital signs** | Điều dưỡng | Bắt đầu từ T01 → kiểm tra giờ đo → nhập sáu giá trị với đơn vị → rà lại → lưu. Nếu thiếu trường hoặc sai định dạng, chỉ rõ trường và giữ dữ liệu hợp lệ. Giá trị hợp lệ về định dạng vẫn có thể sinh cảnh báo theo quy tắc được duyệt. | Bản ghi đủ thông tin của lượt đo thường quy cùng phản hồi lưu. Khi chưa có xác nhận máy chủ, thực hiện nhánh T04. | R01, R03, R06, R11–R12 · US02, US08, US12 · UT01–UT02 · S01/F01 |
| **T03 · Resume an interrupted draft** | Điều dưỡng | Tạm rời form sau khi đã nhập một phần → mở lại trong phiên được phép → kiểm tra người nhập, bệnh nhân và đợt điều trị → khôi phục trường đã điền và vị trí đang làm → tiếp tục. Nếu ngữ cảnh đã đổi, đưa người dùng về bước xác minh. | Bản nháp đúng ngữ cảnh đã khôi phục, với các trường hoàn thành và giờ đo hiển thị rõ. | R04, R06 · US01, US03 · UT05 · S02/F02 |
| **T04 · Save offline and verify sync** | Điều dưỡng. IT hỗ trợ khi cần | Sau khi lưu, kiểm tra phản hồi → xác nhận `Pending sync` nếu đã lưu cục bộ → kiểm tra lại khi có mạng → giữ nguyên định danh khi gửi lại → cập nhật theo kết quả. Kiểm tra ngữ cảnh đợt điều trị trước khi chia sẻ. | Bản ghi có trạng thái chính xác. Yêu cầu gửi lại của cùng một lượt tạo một bản ghi. Các lượt độc lập vẫn có tác giả và thời điểm riêng. | R02, R05–R06 · US04–US05, US11 · UT09 · S02/F02 |
| **T05 · Record a linked remeasurement** | Điều dưỡng | Mở lượt đo cần kiểm tra hoặc giữ số đo gốc đang nhập → ghi nguồn và lý do nghi ngờ → nhập lần đo lại và giờ đo → liên kết với số đo gốc. | Hai lần đo phân biệt được, với nguồn, giờ đo và liên kết rõ để bác sĩ đối chiếu. Quy tắc lưu giữ chi tiết cần được xác nhận. | R06, R13 · UT07 · B2 #12–14 · S03/F03 |
| **T06 · Review an abnormal-reading alert** | Bác sĩ hoặc điều dưỡng có quyền | Mở cảnh báo → xác định bệnh nhân, chỉ số và giờ đo → mở đúng bản ghi → xem có lần đo lại hoặc thông tin liên quan hay chưa. Ghi nhận đã xem nếu vai trò và quy tắc cho phép. | Người xem xác định được căn cứ của cảnh báo và trạng thái hiển thị. Chính sách xử lý lâm sàng do khoa xác nhận. | R08, R10 · US08, US10 · UT03 · B2 #15 · S04/F04 |
| **T07 · Compare observation history** | Bác sĩ | Mở đúng bệnh nhân → chọn chỉ số → đối chiếu ít nhất hai lần đo cùng đơn vị → đọc giờ đo và nguồn nếu có → nhận biết khoảng thiếu hoặc dữ liệu cũ. | So sánh được các điểm đo cụ thể dựa trên dữ liệu đã chia sẻ, với mốc thời gian dễ đối chiếu. | R06–R07 · US06 · S04/F04 |
| **T08 · Review ward completeness** | Điều dưỡng trưởng | Mở tổng quan 12 giường → chọn ca hoặc khoảng cần rà → xem lượt ghi kỳ vọng và lượt đã chia sẻ → mở chi tiết các giường cần kiểm tra. Dữ liệu cũ hoặc chưa thể xác minh được hiển thị rõ. | Danh sách giường cần đối chiếu, với trạng thái và giờ đo gần nhất mà người xem có căn cứ xác nhận. | R14 · US07 · UT08 · B2 #16–18 · S05/F05 |
| **T09 · Request and track an amendment** | Điều dưỡng gửi. Người được ủy quyền duyệt | Mở đúng lượt ghi → ghi nội dung cần sửa và lý do → gửi yêu cầu → xem trạng thái chờ hoặc kết quả duyệt. Ghi nhận người thực hiện và giữ dấu vết bản gốc. | Yêu cầu đính chính có trạng thái và lịch sử truy vết. Quyền duyệt và thời điểm công bố bản sửa cần xác nhận. | R09, R15 · US09 · B2 #17 · S06/F06 |
| **T10 · Sign in and switch user on a shared tablet** | Điều dưỡng (thực hiện). IT quản lý tài khoản và thiết bị | Đánh thức máy / màn khóa → đăng nhập cá nhân → kiểm tra tên mình trên thanh trạng thái → làm việc → khóa máy hoặc đăng xuất khi rời / bàn giao. Khi người khác đăng nhập: không thấy bản nháp và hàng đợi của người trước, không thể nộp chúng dưới tên mình. Đăng nhập sai hoặc quên mật khẩu → IT hỗ trợ theo chính sách tài khoản. | Phiên làm việc gắn đúng tác giả. Mọi bản ghi, bản nháp và yêu cầu sửa đều mang tên người thực hiện. Chuyển giao máy không lẫn dữ liệu giữa hai người. | R05, R09 · US11 · UT05 (khóa/mở lại) · B2 #19 · S01/F01, S02/F02 |

### Quyết định về T10

**T10 là "Sign in and switch user on a shared tablet"**, không phải xuất bản giấy. Lý do:

1. **Bằng chứng mạnh hơn.** B2 #19 (Loan: dùng chung thì "ai nhập thì phải biết rõ là ai"), US11, R05, báo cáo A1 tr. 6 ("Shared device ownership must not become shared clinical authorship"), empathy map của Khôi ("Who is signed in?", "Manages accounts"). Ngược lại, trong B2 không ai yêu cầu xuất bản giấy; task đó chỉ đến từ UT04.
2. **Đủ người dùng theo đề.** CONTEXT liệt kê IT là người dùng liên quan; đây là task duy nhất IT có vai trò chính.
3. **Là điều kiện an toàn cho các task khác.** T02, T03, T04 và T09 đều dựa vào việc biết đúng ai đang thao tác (tác giả bản ghi, bản nháp đúng người).

**Xuất bản giấy không bị bỏ:** chuyển thành nhánh tùy chọn trong S05/F05 (Loan đối chiếu với phiếu giấy), ghi rõ là đề xuất chờ mẫu phiếu được duyệt. Truy vết R11 · US12 · UT04 vẫn còn qua T02 (bước ghi giấy song song) và F05.

**Thứ tự trình bày trong báo cáo:** giữ mã T10 để khớp mọi bảng, nhưng trong mục "Task models per user group" ghi rõ T10 là task đầu ca, xảy ra trước T01.

### Mẫu triển khai HTA cho T02

**Mục tiêu 0** — Ghi bộ chỉ số thường quy cho đúng bệnh nhân và biết kết quả lưu.

**Điều kiện bắt đầu** — Điều dưỡng có phiên làm việc được phép, đã xác minh bệnh nhân qua T01 và có số đo của lượt hiện tại.

1. Kiểm tra thông tin bệnh nhân và giờ lấy số đo.
2. Nhập đủ sáu giá trị, đối chiếu từng nhãn và đơn vị.
3. Rà lại giờ đo và các giá trị theo nguồn số đo, rồi chọn `Save observation`.
4. Đọc phản hồi lưu và kiểm tra bản ghi hiển thị đúng bệnh nhân.

**Plan 0** — Thực hiện 1 → 2 → 3 → 4. Khi có lỗi ở một trường, quay về trường đó và giữ số đã nhập ở các trường khác. Khi rời giữa chừng, tiếp tục qua T03. Khi chưa nhận xác nhận của máy chủ, theo nhánh T04. Việc ghi giấy được thực hiện theo quy trình khoa.

**Product** — Một lượt ghi có sáu giá trị, đơn vị, bệnh nhân, đợt điều trị, giờ đo và tác giả. Với đường đi thường quy đã nhận xác nhận máy chủ, trạng thái cuối là `Shared`. Nhánh T04 chỉ ghi `Pending sync` sau khi đã xác nhận lưu cục bộ.

### KLM cho T02 — kiểm tra mốc dưới 10 giây

**Ranh giới đo theo UT01** (*Usability Requirements*, tr. 8 và 10):
- Bắt đầu khi chạm chọn bệnh nhân ở Ward overview; người dùng đã đăng nhập và đã có số đo.
- Bao gồm xác minh, 6 giá trị, rà lại và lưu. Kết thúc khi hiện xác nhận đã lưu bền.
- **Mỗi lượt hợp lệ phải dưới 10,0 s**; trung bình không bù được lượt chậm.

**Giả định:**
- Hằng số lấy theo L07 tr. 16: M 1,35 · P 1,10 · B 0,20 · K 0,28 s. Các hằng số này đo cho chuột và bàn phím, áp dụng cho màn cảm ứng là giả định của nhóm. Coi mỗi lần chạm phím số là K vì bàn phím cố định và quen tay; chạm vào nút khác là P+B. Bỏ qua R (thời gian phản hồi hệ thống).
- Bộ số mẫu: 120/75, HR 88, RR 18, SpO₂ 97, Temp 37.2 → 15 lần chạm phím. Giá trị trong ngưỡng nên không hiện hộp xác nhận.

| Bước | Operator | A0 hiện tại (s) | To-be tối ưu (s) |
| --- | --- | --- | --- |
| Tìm và chạm thẻ giường | M+P+B | 2,65 | 2,65 |
| Mở form nhập từ chi tiết giường | P+B | 1,30 | 0 (thẻ giường mở thẳng form) |
| Xác minh tên, mã, đợt điều trị | M | 1,35 | 1,35 |
| Kiểm tra giờ đo (mặc định là bây giờ) | M | 1,35 | 0 (gộp vào bước xác minh, banner hiện giờ) |
| Đọc 6 giá trị từ nguồn | 6×M | 8,10 | 8,10 |
| Gõ 15 phím | 15×K | 4,20 | 4,20 |
| Chuyển trường | 5×(P+B) | 6,50 | 0 (tự chuyển trường khi đủ chữ số) |
| Rà lại | M | 1,35 | 1,35 |
| Lưu | P+B | 1,30 | 1,30 |
| **Tổng** | | **≈ 28,1** | **≈ 19,0** |

**Kết luận đưa vào báo cáo:**
- Ngay cả phương án tối ưu cũng vượt mốc 10 s. Phần lớn thời gian đến từ **6 lần M** (đọc từng giá trị) và các bước bắt buộc về an toàn (chọn, xác minh). Nếu gõ phím chậm như chạm nút thường (P+B mỗi phím) thì tổng còn tăng thêm khoảng 15 s.
- Kể cả theo ranh giới UR02 (không tính chọn giường và xác minh), phương án tối ưu vẫn ≈15 s.
- Hệ quả thiết kế:
  - tự chuyển trường;
  - bỏ bước mở form trung gian;
  - thứ tự trường khớp thứ tự đọc trên monitor để người dùng đọc theo nhóm, giảm số lần M;
  - hộp xác nhận chỉ hiện khi bất thường (A0 đã làm đúng);
  - bỏ `Same as previous`.
- Câu hỏi cho stakeholder: giữ mốc 10 s với ranh giới UT01, hay đổi ranh giới hoặc mốc. KLM là **dự đoán**; con số thật phải đo bằng thử nghiệm với người dùng theo UT01. Không chỉnh hằng số để ra kết quả đẹp.

Nhánh bất thường: cộng thêm hộp xác nhận M+P+B ≈ 2,65 s.

### Selection rules cho T05 (GOMS)

- **Goal:** ghi một số đo đáng tin cho đúng bệnh nhân.
- **Methods:**
  - M1 *Accept-and-record* — ghi giá trị đọc được.
  - M2 *Recheck-and-remeasure* — kiểm tra đầu kẹp, bảo bệnh nhân để yên tay, đo lại, ghi cả số gốc (gắn nhãn nghi ngờ) và số đo lại có liên kết.
- **Selection rules** (dựng lại từ B2 #12–14):
  - Nếu giá trị bất thường **và** không khớp tình trạng quan sát được (vd SpO₂ 82% nhưng bệnh nhân tỉnh, nói chuyện bình thường) → dùng M2.
  - Nếu bất thường và khớp tình trạng → dùng M1 rồi theo quy trình báo bác sĩ của khoa.
  - Nếu giá trị trong ngưỡng → dùng M1.
- **Ràng buộc thiết kế:** ứng dụng **không tự quyết** giá trị nào đáng tin. Ứng dụng chỉ hỗ trợ ghi nguồn, lý do và liên kết. Nhãn nghi ngờ không được xóa số gốc hay biến giá trị bất thường thành bình thường (*Usability Requirements*, tr. 9).

## Scenario và user flow

Đề ấn định 10 task và để nhóm chọn số scenario, flow phù hợp. Đề xuất sáu cặp dưới đây để đủ độ phủ và có thể chọn ra các luồng tiêu biểu cho video. Viết phần scenario theo persona, bối cảnh, động cơ, trở ngại và kết quả mong đợi. Khi vẽ flow, mỗi nhánh nêu điều kiện, màn hình hoặc phản hồi kế tiếp và điểm kết thúc. Khi scenario có nhiều vai trò như S02, flow chính đi theo persona chính và nêu rõ điểm chuyển sang hỗ trợ.

| Scenario / Flow | Persona và tình huống | Nhánh cần thể hiện | Điểm kết thúc |
| --- | --- | --- | --- |
| **S01/F01 · Nhập thường quy ca đêm** | Hương đầu ca đăng nhập trên tablet dùng chung (T10), đeo găng, đã có đủ số đo và cần ghi trong lúc đi buồng. | Đăng nhập đúng tài khoản hay màn hiện tên người khác (→ đăng xuất, đăng nhập lại). Bệnh nhân khớp hay chọn nhầm giường. Các trường hợp lệ hay cần sửa. **Giá trị trong ngưỡng hay vượt ngưỡng:** nếu vượt → cờ cảnh báo im lặng trên form và hộp "Go back and edit / Values are correct · Save" → nếu nghi số đo thì chuyển sang F03 (đo lại), nếu số đúng thì lưu kèm cảnh báo theo quy trình báo bác sĩ của khoa (B2 #2, #6: không bíp ca đêm). Nhãn và nút xác nhận đọc được trong ánh sáng thấp. | Bản ghi `Shared` trên đường đi chính, có hoặc không kèm cảnh báo. Nếu phát sinh gián đoạn hoặc mất mạng, dẫn tới F02. |
| **S02/F02 · Bị gián đoạn rồi mất Wi‑Fi** | Hương rời form để xử lý việc khác, quay lại nhập tiếp rồi chưa nhận được xác nhận lưu từ máy chủ. | Máy đã tự khóa khi Hương rời đi hay chưa: nếu đã khóa → Hương đăng nhập lại (T10) mới thấy bản nháp; nếu người khác đăng nhập trong lúc đó → họ không thấy bản nháp của Hương. Có bản nháp đúng người và đợt điều trị hay cần xác minh lại. Đã lưu cục bộ hay vẫn cần thử lại. Khi có mạng, máy chủ xác nhận hoặc tiếp tục chờ. Khôi hỗ trợ khi lỗi kéo dài theo quyền được duyệt. | Người dùng biết dữ liệu đang ở `Draft`, `Pending sync` hay `Shared` và biết thao tác kế tiếp. |
| **S03/F03 · Ghi lần đo lại** | Long nghi ngờ nguồn số đo và cần lưu bối cảnh của cả lần gốc lẫn lần đo lại. | Đã có lần đo lại hay còn chờ đo lại. Giữ nguyên liên kết khi chuyển qua bước xem lịch sử. | Bác sĩ có thể phân biệt hai lần đo, nguồn và giờ đo sau khi dữ liệu được chia sẻ. |
| **S04/F04 · Từ cảnh báo sang lịch sử** | Trung thấy cảnh báo trực quan khi xem diễn tiến của bệnh nhân. | Mở đúng lượt đo, xem thời điểm, kiểm tra có lần đo lại hay chưa và đọc khoảng dữ liệu còn thiếu. | Trung xác định được giá trị phát cảnh báo và so sánh với lượt đo liên quan. |
| **S05/F05 · Rà khoa trước bàn giao** | Loan cần rà cả 12 giường và đối chiếu với hồ sơ giấy khi cần. | Lượt ghi đã chia sẻ hay chưa hiển thị. Tình trạng đồng bộ chỉ ghi khi màn có dữ liệu xác nhận. Nhánh tùy chọn (đề xuất, không phải task chính): tạo bản xuất theo mẫu được duyệt, hoặc tiếp tục đối chiếu giấy. | Loan có danh sách giường cần kiểm tra, và bản xuất nếu mẫu phiếu đã được duyệt. |
| **S06/F06 · Đính chính bản ghi** | Long phát hiện sai sót ở một lượt đã chia sẻ và cần gửi lý do sửa. | Yêu cầu gửi thành công hay cần bổ sung. Diễn tiến sau đó tùy trạng thái chờ, được duyệt hoặc bị từ chối theo quy trình đề xuất. | Long xem được kết quả yêu cầu. Người có quyền truy vết được bản gốc và lịch sử xử lý. |

### Ví dụ nhánh cần vẽ rõ trong F02

1. Hương mở `Record vital signs`, nhập một phần, rồi có việc cần rời tablet. Bản nhập dở hiện `Draft` trong phiên được phép.
2. Hương trở lại, mở bản nháp và đối chiếu bệnh nhân cùng đợt điều trị. Nếu giường đã đổi người, dừng ở bước xác minh. Nếu vẫn đúng, khôi phục những ô đã điền và tiếp tục.
3. Hương bấm `Save observation`. Nếu máy chủ xác nhận, hiện `Shared`. Nếu máy chưa nhận xác nhận nhưng đã giữ bản ghi cục bộ, hiện `Pending sync`. Nếu chưa lưu được cục bộ, báo lỗi và giữ dữ liệu đang có cho lần thử lại trong phạm vi phiên.
4. Khi máy có mạng, kiểm tra hoặc gửi lại theo cùng định danh lượt ghi và xác minh đợt điều trị gốc. Chỉ đổi sang `Shared` khi máy chủ xác nhận. Nếu chưa nhận phản hồi, giữ trạng thái chờ. Nếu có xung đột đợt điều trị, giữ bản ghi để kiểm tra, báo lý do cho Hương và yêu cầu xác minh trước khi tiếp tục.
5. Trên thiết bị của Loan hoặc Trung, một lượt còn nằm riêng trên máy của Hương chỉ có thể được mô tả là **chưa thấy bản ghi đã chia sẻ**. Khi lượt ghi xuất hiện, hiển thị giờ đo và tác giả của bản gốc.

Căn cứ trình bày gồm [mẫu User Scenarios](<ref_task2/5-User scenarios.docx>), [mẫu User Flows](<ref_task2/4-User flows .docx>) và [L08, trang PDF 9–20 và 29–40](<../../slide/HCI-L08(en).pdf>). Sơ đồ trong báo cáo thể hiện tương tác người dùng. Chi tiết triển khai hàng đợi và kiểm tra bản ghi có thể ghi ngắn ở phần Plan khi nó giải thích kết quả mà người dùng nhìn thấy.

### Cách viết scenario

Theo mẫu Macomb trong file tham chiếu: một đoạn văn kể chuyện (persona, bối cảnh, động cơ, điều họ lo, điều họ chưa biết về hệ thống), sau đó là các bước đánh số, và cuối cùng ghi scenario này bao gồm task nào và đi theo flow nào. L05 tr. 22 gọi đây là "Task Scenarios (of key tasks)". Tên, tuổi và lời nói lấy từ B2, không bịa thêm chi tiết lâm sàng. Lịch đo và số đo là dữ liệu mô phỏng, phải ghi rõ.

### Ký hiệu flow và danh sách màn hình

Theo hình tham chiếu "User Flow — Interaction level": mỗi node là **một màn hình** (thumbnail wireframe hoặc box có tên màn), mũi tên có **nhãn hành động**, **hình thoi** là điểm quyết định, có **nhánh lỗi**. Đây là điểm khác task flow (L08 tr. 20: flowchart cho hội thoại, box là process/event). Một flow phức tạp có thể tách flow con có tên, theo kiểu HSTN (L08 tr. 15).

Chú giải ký hiệu đặt ở đầu phần flow:

| Ký hiệu | Ý nghĩa |
| --- | --- |
| Hình chữ nhật có tên màn | Màn hình |
| Hình chữ nhật nét đứt | Màn đề xuất mới, chưa có trong A0 |
| Hình thoi | Điều kiện / quyết định |
| Hình tròn | Bắt đầu / kết thúc |
| Nhãn trạng thái | `Draft` · `Pending sync` · `Shared` |

Danh sách màn hình dùng chung (giữ đúng tên tiếng Anh):

| Màn | Có trong A0? | Dùng ở flow |
| --- | --- | --- |
| Sign in / Lock screen | Đề xuất (A0 chỉ có Sign out và Wipe lock) | F01, F02 (T10) |
| Ward overview (12 beds) | Có | Tất cả |
| Bed detail + Observation history | Có | F01, F03, F04, F06 |
| Record vital signs (form + keypad) | Có | F01, F02, F03 |
| Abnormal confirm dialog | Có | F01 |
| Saved toast + Undo | Có | F01 |
| Resume draft banner | Đề xuất | F02 |
| Sync status / Pending queue | Đề xuất (A0 hiện cố định "Synced") | F02, F05 |
| Remeasure (link to original) | Đề xuất | F03 |
| Alerts queue (Acknowledge) | Có | F04 |
| Trend chart / compare readings | Đề xuất (A0 có bảng lịch sử) | F04 |
| Ward completeness view (shift) | Đề xuất mở rộng từ Ward overview | F05 |
| Amendment request + status | Đề xuất | F06 |
| Paper export preview | Đề xuất | F05 (tùy chọn) |
| Alert limits (head nurse) | Có | Không thuộc 10 task; ghi là ngưỡng chỉ minh họa |
| Wipe lock (cleaning) | Có | Ghi chú môi trường trong F01 |

Công cụ vẽ: FigJam hoặc draw.io, xuất PNG/SVG đủ lớn rồi **nhúng vào PDF** (đề không nhận ảnh rời).

### Rà flow theo L08 — dialogue analysis

Sau khi vẽ, rà từng flow theo các thuộc tính hội thoại ở L08 tr. 30–44 và đưa kết quả thành một mục ngắn trong báo cáo. Đây là cách áp dụng "Task scenario walkthrough" (L05 tr. 10, L09 tr. 7): đi lại từng scenario trên flow để tìm nhánh còn thiếu.

| Thuộc tính | Câu hỏi kiểm tra cho PulseCare |
| --- | --- |
| Completeness | Đã có nhánh: mất Wi‑Fi **sau** khi bấm Save, giường đổi bệnh nhân khi đang có nháp, hai điều dưỡng nhập cùng giường, pin yếu? |
| Determinism | Một hành động chỉ dẫn tới một kết quả: bấm Save khi offline luôn ra `Pending sync`, không lúc thế này lúc thế khác? |
| Consistency | Cùng nhãn trạng thái và vị trí nút ở mọi màn, ở cả chế độ ngày và đêm? |
| Reachability | Từ cảnh báo có tới được bản ghi gốc và lần đo lại không? Từ Ward overview tới được giường thiếu dữ liệu trong 1 chạm không? |
| Reversibility | Có quay lại được không (Undo sau lưu, yêu cầu đính chính) — khác với xóa dấu vết? |
| **Dangerous states** | (1) Lưu vào nhầm bệnh nhân. (2) Bản nháp được người đăng nhập sau tiếp tục và nộp. (3) **`Clear` đặt sát `Save observation`**, xóa cả 6 ô không hỏi lại và không Undo — chạm trượt khi đeo găng là mất dữ liệu, đúng ví dụ "layout matters" (L08 tr. 41–43). To-be: chuyển `Clear` lên góc trên của form, xa `Save observation`, và sau khi xóa hiện toast có `Undo`. Không dùng hộp hỏi lại vì thêm M+P+B cho mọi lần dùng, trong khi Undo chỉ tốn thời gian khi thực sự chạm nhầm. (4) Hiểu `Pending sync` là đã gửi cho bác sĩ. |
| Visibility (lexical) | Trạng thái và người đang đăng nhập luôn nhìn thấy, đọc được khi ánh sáng thấp, không phụ thuộc âm thanh hay chỉ màu? |

## Các điểm cần giữ trạng thái đề xuất

| Điểm cần xác nhận | Cách thể hiện trong bài |
| --- | --- |
| **Mốc dưới 10 giây** | Hương nêu mong muốn ở B2 #5. Báo cáo chính, UR02, xem đây là mốc cần kiểm chứng và tính từ lúc mở form của bệnh nhân đã xác minh. Tài liệu *Usability Requirements*, UT01, tính từ lúc chọn bệnh nhân ở tổng quan và bao gồm xác minh. Nếu cần một quy ước cho bài, dùng UT01 đã mô tả chi tiết, nêu lý do và ghi rõ kết quả thực tế cần đo. UT01 rất chặt: mỗi lượt hợp lệ phải dưới 10,0 s, đo tới khi hiện xác nhận lưu bền (tr. 10). KLM dự đoán ≈19 s ngay cả với phương án tối ưu (xem mục KLM), nên đưa vào câu hỏi cho stakeholder. |
| **Giờ đo và lịch ghi** | Giữ giờ thực tế lấy số đo, giờ nhập và xác nhận đồng bộ riêng. Khi minh họa ca trực, ghi lịch đo là dữ liệu giả định của scenario. Lịch ghi vận hành cần được khoa xác nhận. |
| **Cảnh báo** | Ngưỡng, mức độ, cách xử lý cảnh báo lặp và ý nghĩa của `Acknowledged` tiếp tục để mở. Dùng dữ liệu mô phỏng và mô tả cảnh báo theo quy tắc được duyệt trong thiết kế. Các ngưỡng demo chỉ minh họa giao diện. |
| **Phiếu giấy** | Giữ bước ghi giấy trong quy trình. Mẫu xuất, phạm vi xuất và quyền sử dụng bản xuất cần xác nhận. |
| **Đính chính và phân quyền** | Dùng vai trò người được ủy quyền cho nhánh duyệt. Giữ thời điểm bản sửa có hiệu lực, phạm vi quyền xem và danh tính người có quyền duyệt là câu hỏi quản trị. |
| **Tablet dùng chung và lưu cục bộ** | Báo cáo chính dùng giả định tablet dùng chung. Loan ở B2 #19 chưa biết phương án cấp máy cụ thể. Việc giữ bản nháp qua đăng nhập lại hoặc khởi động lại, thời gian lưu và bảo vệ hàng đợi cần được IT xác nhận. |

## Trình tự viết và rà bài

1. **Viết T01–T04 và dựng F01–F02 trước.** Dùng cùng tên trạng thái, giờ đo, ngữ cảnh bệnh nhân và quy tắc hiển thị khi mất kết nối trong cả phần task, scenario và flow.
2. **Hoàn thiện T05–T10 và F03–F06.** Đối chiếu các luồng có giao nhau. F03 giữ bối cảnh lần đo lại mà F04 cần đọc. F05 dùng cùng quy tắc đồng bộ với F02. F06 giữ lịch sử đính chính để bản xuất tùy chọn trong F05 lấy được nội dung đã có hiệu lực. T10 (đăng nhập) nằm ở đầu F01 và ở nhánh khóa/mở lại của F02.
3. **Rà từng flow bằng dữ liệu mô phỏng.** Thử nhầm giường 5/6, giường đổi bệnh nhân, gián đoạn giữa form, mất Wi‑Fi sau nút Save, máy chủ nhận nhưng thiết bị chưa nhận phản hồi, hai điều dưỡng nhập hai lượt độc lập, và bàn giao khi dữ liệu còn cục bộ. Đối chiếu từng điểm kết thúc với *Product* của task tương ứng.
4. **Rà các tiêu chí usability.** Đo hiệu quả qua đúng bệnh nhân, số đo, giờ đo và hiểu đúng trạng thái. Đo hiệu suất qua thời gian hoàn thành theo ranh giới đã ghi. Dùng phản hồi dễ dùng và nhận xét sau thao tác để xem mức hài lòng. Các con số trong tài liệu hiện là mục tiêu đánh giá. Walkthrough dùng để tìm chỗ thiếu nhánh trước khi đo hiệu năng với người dùng. [L01 – Usability](<../../slide/HCI-L01(en).pdf>) · [L12 – Evaluation](<../../slide/HCI-L12(en).pdf>)
5. **Đóng gói PDF và chuẩn bị video.** Đặt bảng truy vết ở đầu phần phân tích, nhúng flow đủ lớn để đọc nhãn và điều kiện nhánh, rồi nộp kèm bốn tài liệu hỗ trợ. Có thể chọn F01, F02 và F04 hoặc F05 làm ví dụ trong video để trình bày trọn một luồng nhập, một luồng ngoại lệ và một luồng đọc lại dữ liệu tùy thời lượng.

## Cấu trúc báo cáo task2 đề xuất

Viết **tiếng Anh**, cùng giọng văn với báo cáo A1. Phần thân viết dứt khoát; các điểm chưa chốt gom vào mục 6, không rải "cần xác nhận" khắp bài.

0. **Title + group + date** (tên nhóm, thành viên như *Usability Requirements*).
1. **Introduction & scope** — 1/2 trang: bối cảnh ICU, phạm vi, nguồn bằng chứng (B2 20 lượt ngày 08/11, báo cáo A1, Usability Requirements), mô hình đã dùng và lý do.
2. **Task models per user group** — bảng: nhóm người dùng → các task → tần suất (L05 tr. 22).
3. **Task analysis T01–T10**
   - Bảng truy vết tổng (task ↔ R/US/UT/B2 ↔ S/F).
   - Mỗi task: Header → Process (As-is/To-be, HTA text với Plan, sơ đồ HTA cho T02/T03+T04/T08) → Product (bảng L06 tr. 44 + thuộc tính L07 tr. 8 + design implications).
   - 3.x **KLM for T02** và **Selection rules for T05**.
4. **User scenarios S01–S06** — dạng văn kể chuyện, mỗi scenario khoảng 1/2 trang.
5. **User flows F01–F06** — chú giải ký hiệu, danh sách màn hình, 6 sơ đồ, mục **Dialogue analysis** theo L08.
6. **Open questions for stakeholders** — mốc 10 s, ngưỡng cảnh báo và ý nghĩa Acknowledge, quy trình duyệt đính chính, tablet dùng chung hay riêng, lưu cục bộ, mẫu phiếu giấy, `Same as previous`.
7. **Appendix** — User personas, User stories, Empathy map (đã sửa Trung), Usability Requirements.

## Checklist trước khi nộp task2

- [x] Đã chốt T10 = Sign in / switch user; xuất bản giấy là nhánh tùy chọn trong F05.
- [ ] 10 task đủ Process + Product, cùng mức chi tiết; HTA đánh số đúng và nhất quán (L07 tr. 32).
- [ ] Có ít nhất 2 mô hình ngoài HTA text (KLM T02, selection rule T05) và sơ đồ HTA cho task chính.
- [ ] Mỗi task có ít nhất một scenario và một flow; điểm kết thúc của flow khớp với Product của task.
- [ ] Mọi flow có hình thoi quyết định, nhánh lỗi, tên màn theo danh sách chung; màn đề xuất dùng nét đứt.
- [ ] Đã rà dialogue analysis theo L08 cho cả 6 flow.
- [ ] Dẫn B2 đúng số lượt và ngày (20 lượt, 08/11/2026).
- [ ] Sửa empathy map của Trung: SAYS "Show the whole sheet" → "Warn me early", xuất lại PDF.
- [ ] Nhờ một người không viết phần này đọc lại (L07 tr. 32: "have a second person look it over").
- [ ] Xuất **một file PDF**, sơ đồ đọc được khi phóng to, kèm 4 tài liệu A1. Nộp trước **12:00 ngày 30/11/2026** (được nộp nhiều lần).
- [ ] Gửi S01–S06 và F01–F06 đã chốt cho người làm video (task1).
