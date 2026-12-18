# Lộ trình 30 ngày — Agent, MCP, triển khai, kiểm định, kiếm tiền

Mỗi ngày 2–4 giờ. Bỏ toán nặng; chỉ học lý thuyết khi nó giúp sản phẩm chạy tốt hơn. Mỗi ngày phải có sản phẩm bàn giao đo được.

| Ngày | Học và làm | Sản phẩm bàn giao |
|---:|---|---|
| 1 | Dựng môi trường, Git/GitHub, khóa bí mật an toàn | Kho cá nhân chạy được, README đầu tiên |
| 2 | LLM API, token, chi phí, đầu ra JSON | Một script gọi LLM có kiểm tra đầu ra |
| 3 | Prompt hệ thống và few-shot cho một việc thật | Bộ prompt phiên bản 1 |
| 4 | Function calling: thiết kế công cụ đầu tiên | Công cụ đọc/tìm dữ liệu chạy thật |
| 5 | MCP là gì, client/server, transport | Sơ đồ MCP của sản phẩm |
| 6 | Dựng MCP server tối thiểu | MCP server chạy local |
| 7 | Thêm resources/prompts/tools vào MCP | 3 công cụ dùng được |
| 8 | Phân quyền, giới hạn phạm vi, nhật ký công cụ | Bảng quyền và nhật ký |
| 9 | Kiểm thử MCP: lỗi, timeout, retry, idempotency | Bộ kiểm thử MCP |
| 10 | Đóng gói MCP server + tài liệu | Gói MCP sẵn sàng chia sẻ |
| 11 | Vòng lặp Agent và điều kiện dừng | Agent tối thiểu |
| 12 | Lập kế hoạch, chia nhiệm vụ, trạng thái | Agent làm việc nhiều bước |
| 13 | Bộ nhớ ngắn/dài hạn và truy hồi | Agent nhớ đúng ngữ cảnh |
| 14 | RAG: chia tài liệu, embedding, trích dẫn | Hỏi đáp tài liệu có nguồn |
| 15 | Chống bịa đặt và kiểm tra đầu ra | Cổng kiểm tra câu trả lời |
| 16 | Agent dùng trình duyệt/công cụ web an toàn | Agent nghiên cứu có nhật ký |
| 17 | Con người phê duyệt hành động nhạy cảm | Cổng phê duyệt |
| 18 | Xử lý lỗi công cụ và khôi phục | Agent không chết khi công cụ lỗi |
| 19 | Giới hạn bước, chi phí, tốc độ | Bảng ngân sách Agent |
| 20 | Bộ ca kiểm thử vàng cho Agent | 20 ca kiểm thử thật |
| 21 | Chấm điểm Agent: đúng, chi phí, độ trễ | Báo cáo kiểm định |
| 22 | Kiểm thử đối kháng và prompt injection | Danh sách tấn công đã chặn |
| 23 | Đóng gói Agent thành skill | Skill cài lại được |
| 24 | Backend API, xác thực, giới hạn tốc độ | API production tối thiểu |
| 25 | Docker, staging, CI/CD, rollback | Triển khai lặp lại được |
| 26 | Giám sát, nhật ký, cảnh báo, sao lưu | Bảng theo dõi vận hành |
| 27 | Trang bán hàng, định giá, bản dùng thử | Trang giới thiệu sản phẩm |
| 28 | Đưa 3 người dùng thật dùng thử | Phản hồi thật, sửa lỗi thật |
| 29 | Hoàn thiện hồ sơ GitHub và bài chia sẻ | Kho công khai có uy tín |
| 30 | Ra mắt nhỏ, đo doanh thu/chỉ số, kế hoạch 90 ngày | Bản ra mắt và kế hoạch tiếp theo |

## Nguyên tắc

- Không học hết 523 bài trong 30 ngày; 523 bài là bản đồ tra cứu dài hạn.
- Mỗi tuần chọn một vấn đề có người thật cần và sẵn sàng trả tiền.
- Mọi Agent phải có giới hạn bước, giới hạn chi phí, nhật ký và cổng phê duyệt cho hành động nhạy cảm.
- Điểm chất lượng phải đến từ ca kiểm thử và người dùng thật, không tự chấm cảm tính.
