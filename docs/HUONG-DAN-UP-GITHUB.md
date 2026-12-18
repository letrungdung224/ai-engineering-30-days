# Hướng dẫn đưa kho lên GitHub

Chưa tự động đăng. Chỉ thực hiện sau khi chủ kho duyệt bản cuối.

## Cách 1 — Dùng Git trên máy tính

1. Giải nén gói zip, mở thư mục kho.
2. Tạo kho trống trên GitHub, ví dụ `ai-engineering-30-ngay`, không tick tạo README/LICENSE (vì kho đã có sẵn).
3. Trong thư mục kho, chạy:

```bash
git init
git add .
git commit -m "Khoi tao AI Engineering 30 ngay: 20 giai doan, 523 bai"
git branch -M main
git remote add origin https://github.com/<ten-github>/ai-engineering-30-ngay.git
git push -u origin main
```

4. Mở trang GitHub kiểm tra README, LICENSE, ROADMAP-30-NGAY.md và thư mục phases hiển thị đúng.
5. Điền phần About: mô tả ngắn, website nếu có, chủ đề: `ai-agent`, `mcp`, `llm`, `vietnamese`, `ai-engineering`.

## Cách 2 — Kéo thả trên web

Tạo kho trống trên GitHub rồi dùng **uploading an existing file** để tải toàn bộ thư mục. Cách này chậm với 523 bài; ưu tiên Cách 1.

## Kiểm tra trước khi công khai

- [ ] Không có `.env`, khóa API, mật khẩu, dữ liệu cá nhân.
- [ ] README ghi nguồn cảm hứng và giấy phép rõ ràng.
- [ ] Chạy `python3 scripts/kiem-tra-kho.py` đạt.
- [ ] Tên file không dấu tiếng Việt, không khoảng trắng.
