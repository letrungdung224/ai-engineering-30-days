![AI Engineering 30 Days — 20 phases, 523 lesson outlines](assets/cover.svg)

![License](https://img.shields.io/badge/license-MIT-blue) ![GitHub stars](https://img.shields.io/github/stars/letrungdung224/ai-engineering-30-days?style=flat) ![Author](https://img.shields.io/badge/author-L%C3%AA%20Trung%20D%C5%A9ng-teal)

[EnterFun — www.enterfun.app](https://www.enterfun.app) · [GitHub @letrungdung224](https://github.com/letrungdung224) · [Báo lỗi / Report a bug](https://github.com/letrungdung224/ai-engineering-30-days/issues/new/choose) · [Đóng góp / Contributing](CONTRIBUTING.md)

# AI Engineering From First Principles — A 30-Day Roadmap for Product Builders
# AI Engineering Từ Đầu — Lộ trình 30 ngày cho người làm sản phẩm


![Lộ trình 4 tuần / The 4-week roadmap](assets/demo.svg)

**English** · [Tiếng Việt](#tiếng-việt)

An original Vietnamese learning repository with **20 phases and 523 lesson outlines**, focused on **AI agents, MCP (Model Context Protocol), production deployment, evaluation, and turning skills into revenue**. Heavy mathematics is reduced to the minimum you can use immediately.

> You do not need to finish all 523 lessons in 30 days. The 30-day roadmap is the fast path; the 523 lessons are your long-term reference map.

## Who this is for

- Indie builders and freelancers who want to ship AI products people will pay for.
- Developers who can call an LLM API but want reliable agents, tools, and evaluation.
- Founders and product makers who need a practical map from prototype to production.
- Vietnamese learners who want original material in Vietnamese, with English terms explained plainly.

## What you will build

By following the 30-day roadmap you will ship, step by step:

1. A working LLM script with structured JSON output and cost checks.
2. Your first tool-calling workflow and a minimal MCP server.
3. An agent with planning, memory, retrieval, approval gates, and error recovery.
4. A golden test set, evaluation report, and prompt-injection defenses.
5. A production API with Docker, CI/CD, monitoring, backups, and rollback.
6. A small public launch with real users, real feedback, and a 90-day plan.

## Quick start

1. Read [ROADMAP-30-NGAY.md](ROADMAP-30-NGAY.md) — the 30-day roadmap (Vietnamese).
2. Ship exactly one measurable deliverable per day.
3. Look up detailed lessons in [phases/](phases/) when you need them.
4. Browse the full catalogue of 523 lessons in [docs/DANH-MUC-523-BAI.md](docs/DANH-MUC-523-BAI.md).

## The 30-day roadmap at a glance

| Week | Focus | Deliverable |
|---:|---|---|
| 1 (Days 1–7) | Environment, LLM APIs, prompts, tool calling, MCP basics | A minimal MCP server with 3 working tools |
| 2 (Days 8–14) | MCP permissions, testing, agent loop, planning, memory, RAG | A multi-step agent that remembers context |
| 3 (Days 15–21) | Anti-hallucination checks, browser tools, approval gates, evaluation | A golden test set and evaluation report |
| 4 (Days 22–30) | Security, packaging as a skill, production API, launch | A small public launch with real users |

Each day takes about 2–4 hours. Theory is included only when it helps the product work better.

## The 20 phases

| Phase | English | Tiếng Việt |
|---:|---|---|
| 00 | Setup and tooling | Cài đặt công cụ |
| 01 | Minimum mathematics | Toán tối thiểu |
| 02 | Machine learning foundations | Học máy nền tảng |
| 03 | Deep learning foundations | Học sâu nền tảng |
| 04 | Computer vision | Thị giác máy tính |
| 05 | Natural language processing | Xử lý ngôn ngữ |
| 06 | Speech and audio | Âm thanh, giọng nói |
| 07 | Transformers | Transformer |
| 08 | Generative AI | AI tạo sinh |
| 09 | LLMs from scratch | LLM từ đầu |
| 10 | LLM fine-tuning | Tinh chỉnh LLM |
| 11 | LLMs in products | LLM trong sản phẩm |
| 12 | Multimodal AI | Đa phương thức |
| 13 | MCP and tools | MCP và công cụ |
| 14 | Agent engineering | Kỹ thuật Agent |
| 15 | Autonomous multi-agent systems | Đa Agent tự chủ |
| 16 | Evaluation and safety | Kiểm định, an toàn |
| 17 | Production deployment | Triển khai production |
| 18 | Products that earn money | Sản phẩm kiếm tiền |
| 19 | Capstone projects | Dự án tổng kết |

Every lesson outline includes: objective, core knowledge, hands-on practice, a deliverable, and an evaluation checklist.

## Repository structure

- `phases/00-...` to `phases/19-...` — 20 phases, 523 lessons (`bai-001.md` to `bai-523.md`).
- `ROADMAP-30-NGAY.md` — the condensed 30-day roadmap.
- `docs/DANH-MUC-523-BAI.md` — full catalogue of all 523 lessons.
- `docs/HUONG-DAN-UP-GITHUB.md` — how to publish this repository on GitHub.
- `scripts/kiem-tra-kho.py` — checks phase count, lesson count, and basic links.
- `MANIFEST.json` — file list with SHA-256 checksums.

## Principles

- Ship one measurable deliverable every day; do not just read.
- Every agent must have step limits, cost limits, logs, and human approval for sensitive actions.
- Quality scores come from test cases and real users, never from self-assessment.
- Each week, pick one real problem that real people need and would pay to solve.
- Keep secrets out of the repository; use environment variables and a secrets manager.

## Inspiration and copyright

The phase-based learning structure was inspired by the open-source project **AI Engineering From Scratch** by Rohit Ghumare (github.com/rohitg00/ai-engineering-from-scratch), released under the MIT License. This repository **does not copy its content verbatim**: all lessons, examples, the 30-day roadmap, and wording here are original Vietnamese material by Lê Trung Dũng. If you later add any code or material taken from the original project, keep its copyright notice and MIT License for that part.

## License

MIT — see [LICENSE](LICENSE). You may use, modify, share, and use this commercially, provided you keep the copyright and license notices.

## Author

**Lê Trung Dũng** — building practical AI products, evaluated with real metrics and real users.
GitHub: [@letrungdung224](https://github.com/letrungdung224)

---

<a id="tiếng-việt"></a>

## Tiếng Việt

Kho học tập nguyên bản tiếng Việt gồm **20 giai đoạn, 523 bài khung**, tập trung vào **AI Agent, MCP (Model Context Protocol — giao thức kết nối mô hình AI với công cụ), triển khai production (môi trường chạy thật), kiểm định và biến kỹ năng thành doanh thu**. Toán nặng được rút xuống mức tối thiểu dùng ngay.

> Bạn không cần học hết 523 bài trong 30 ngày. Lộ trình 30 ngày là đường đi nhanh; 523 bài là bản đồ tra cứu dài hạn.

### Kho này dành cho ai

- Người làm sản phẩm độc lập, freelancer muốn tạo sản phẩm AI có người trả tiền.
- Lập trình viên đã gọi được API của mô hình ngôn ngữ lớn (LLM), muốn làm Agent, công cụ và kiểm định đáng tin cậy.
- Nhà sáng lập, người làm sản phẩm cần bản đồ thực tế từ bản thử đến sản phẩm chạy thật.
- Người học Việt Nam muốn tài liệu nguyên bản tiếng Việt, thuật ngữ tiếng Anh được giải thích dễ hiểu.

### Bạn sẽ xây được gì

Đi theo lộ trình 30 ngày, bạn sẽ lần lượt tạo ra:

1. Một chương trình gọi LLM chạy thật, đầu ra JSON có cấu trúc và kiểm tra chi phí.
2. Quy trình gọi công cụ đầu tiên và một máy chủ MCP tối thiểu.
3. Một Agent có lập kế hoạch, bộ nhớ, truy hồi tài liệu, cổng phê duyệt và khả năng khôi phục khi lỗi.
4. Bộ ca kiểm thử vàng, báo cáo kiểm định và cách chống tấn công chèn lệnh (prompt injection).
5. API chạy thật với Docker, CI/CD (tự động kiểm tra và triển khai), giám sát, sao lưu và quay lui phiên bản.
6. Một lần ra mắt nhỏ với người dùng thật, phản hồi thật và kế hoạch 90 ngày.

### Bắt đầu nhanh

1. Đọc [ROADMAP-30-NGAY.md](ROADMAP-30-NGAY.md) — lộ trình 30 ngày.
2. Mỗi ngày làm đúng một sản phẩm bàn giao đo được.
3. Tra cứu bài chi tiết trong [phases/](phases/) khi cần.
4. Xem toàn bộ danh mục 523 bài tại [docs/DANH-MUC-523-BAI.md](docs/DANH-MUC-523-BAI.md).

### Lộ trình 30 ngày tóm tắt

| Tuần | Trọng tâm | Sản phẩm bàn giao |
|---:|---|---|
| 1 (Ngày 1–7) | Môi trường, API LLM, prompt, gọi công cụ, MCP cơ bản | Máy chủ MCP tối thiểu với 3 công cụ chạy được |
| 2 (Ngày 8–14) | Phân quyền MCP, kiểm thử, vòng lặp Agent, lập kế hoạch, bộ nhớ, RAG (hỏi đáp tài liệu có nguồn) | Agent nhiều bước nhớ đúng ngữ cảnh |
| 3 (Ngày 15–21) | Chống bịa đặt, công cụ trình duyệt, cổng phê duyệt, kiểm định | Bộ ca kiểm thử vàng và báo cáo kiểm định |
| 4 (Ngày 22–30) | Bảo mật, đóng gói thành skill (kỹ năng tái sử dụng), API chạy thật, ra mắt | Ra mắt nhỏ với người dùng thật |

Mỗi ngày khoảng 2–4 giờ. Chỉ học lý thuyết khi nó giúp sản phẩm chạy tốt hơn.

### 20 giai đoạn

| Giai đoạn | Tiếng Việt | English |
|---:|---|---|
| 00 | Cài đặt công cụ | Setup and tooling |
| 01 | Toán tối thiểu | Minimum mathematics |
| 02 | Học máy nền tảng | Machine learning foundations |
| 03 | Học sâu nền tảng | Deep learning foundations |
| 04 | Thị giác máy tính | Computer vision |
| 05 | Xử lý ngôn ngữ | Natural language processing |
| 06 | Âm thanh, giọng nói | Speech and audio |
| 07 | Transformer | Transformers |
| 08 | AI tạo sinh | Generative AI |
| 09 | LLM từ đầu | LLMs from scratch |
| 10 | Tinh chỉnh LLM | LLM fine-tuning |
| 11 | LLM trong sản phẩm | LLMs in products |
| 12 | Đa phương thức | Multimodal AI |
| 13 | MCP và công cụ | MCP and tools |
| 14 | Kỹ thuật Agent | Agent engineering |
| 15 | Đa Agent tự chủ | Autonomous multi-agent systems |
| 16 | Kiểm định, an toàn | Evaluation and safety |
| 17 | Triển khai production | Production deployment |
| 18 | Sản phẩm kiếm tiền | Products that earn money |
| 19 | Dự án tổng kết | Capstone projects |

Mỗi bài khung gồm: mục tiêu, kiến thức chính, thực hành, sản phẩm bàn giao và danh sách kiểm định.

### Cấu trúc kho

- `phases/00-...` đến `phases/19-...` — 20 giai đoạn, 523 bài (`bai-001.md` đến `bai-523.md`).
- `ROADMAP-30-NGAY.md` — lộ trình rút gọn 30 ngày.
- `docs/DANH-MUC-523-BAI.md` — danh mục đầy đủ 523 bài.
- `docs/HUONG-DAN-UP-GITHUB.md` — hướng dẫn đưa kho lên GitHub.
- `scripts/kiem-tra-kho.py` — kiểm tra số giai đoạn, số bài và liên kết cơ bản.
- `MANIFEST.json` — danh sách file kèm mã kiểm tra SHA-256.

### Nguyên tắc

- Mỗi ngày giao một sản phẩm đo được; đừng chỉ đọc.
- Mọi Agent phải có giới hạn bước, giới hạn chi phí, nhật ký và cổng phê duyệt cho hành động nhạy cảm.
- Điểm chất lượng đến từ ca kiểm thử và người dùng thật, không tự chấm cảm tính.
- Mỗi tuần chọn một vấn đề thật, có người thật cần và sẵn sàng trả tiền.
- Không đưa khóa bí mật vào kho; dùng biến môi trường và nơi lưu bí mật an toàn.

### Nguồn cảm hứng và bản quyền

Cấu trúc học theo giai đoạn được truyền cảm hứng từ dự án mã nguồn mở **AI Engineering From Scratch** của Rohit Ghumare (github.com/rohitg00/ai-engineering-from-scratch), phát hành theo giấy phép MIT. Kho này **không sao chép nguyên văn** nội dung của dự án gốc: toàn bộ bài học, ví dụ, lộ trình 30 ngày và cách diễn đạt ở đây là nội dung nguyên bản tiếng Việt của Lê Trung Dũng. Nếu sau này bạn đưa vào bất kỳ đoạn mã/tài liệu nào lấy từ dự án gốc, hãy giữ nguyên thông báo bản quyền và giấy phép MIT của phần đó.

### Giấy phép

MIT — xem [LICENSE](LICENSE). Bạn được dùng, sửa, chia sẻ và dùng thương mại, với điều kiện giữ thông báo bản quyền và giấy phép.

### Tác giả

**Lê Trung Dũng** — xây dựng sản phẩm AI thực tế, kiểm định bằng số đo và người dùng thật.
GitHub: [@letrungdung224](https://github.com/letrungdung224)

---

## Dự án khác của Lê Trung Dũng / More by Lê Trung Dũng

- [AI Engineering 30 Days](https://github.com/letrungdung224/ai-engineering-30-days) — lộ trình 30 ngày, 20 giai đoạn, 523 bài khung về AI Agent, MCP, kiểm định và triển khai. / A 30-day roadmap, 20 phases, 523 lesson outlines on AI agents, MCP, evaluation and deployment.
- [Chuẩn Bộ Công Thương cho website](https://github.com/letrungdung224/bo-cong-thuong-website) — quy trình, 8 mẫu chính sách và mã kiểm tra hồ sơ online.gov.vn (bản cơ bản miễn phí). / Workflow, 8 policy templates and checker scripts for online.gov.vn filings (free basic edition).
- [EasySend](https://github.com/letrungdung224/easysend) — gửi chữ, ảnh, file giữa máy tính và điện thoại qua mã QR. / Send text, images and files between computer and phone via QR.
- [VietQR Generator](https://github.com/letrungdung224/vietqr-generator) · [Bỏ dấu tiếng Việt & tạo slug](https://github.com/letrungdung224/bo-dau-tieng-viet) · [Đọc số thành chữ](https://github.com/letrungdung224/doc-so-thanh-chu)
- Công cụ dùng ngay trên trình duyệt / Browser tools you can use right away: [EnterFun — www.enterfun.app](https://www.enterfun.app)
- GitHub: [@letrungdung224](https://github.com/letrungdung224)
