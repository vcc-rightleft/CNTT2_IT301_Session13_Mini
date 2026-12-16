# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

## 1. Các cuộc trò chuyện với AI

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---|---|---|---|
| 1 | ChatGPT | (người dùng tự điền link chia sẻ cuộc trò chuyện) | Hoàn thiện bản tham khảo mã nguồn, test, phân tích và nhật ký; có hỗ trợ cả phần AI-0 |

## 2. Giữ – sửa – loại bỏ (ai_thong_ke.py)

| Hàm | Quyết định | Dữ liệu thử chứng minh | Lý do |
|---|---|---|---|
| ai_tong_kwh | Giữ | kWh 10, 20 → 30 | Cộng đúng mọi phiên |
| ai_bo_phien_xong | Sửa bằng bo_phien_xong | Hai phiên xong liền nhau, một đang sạc | Bản gốc bỏ sót phiên và làm đổi đầu vào |
| ai_dem_luot | Tối ưu bằng dem_luot | B, A, B → (B, 2), (A, 1) | Giữ thứ tự đầu tiên, giảm số lần duyệt |

## 3. Kiểm chứng mã AI

Bản ai_bo_phien_xong có sẵn trong starter-kit xoá phần tử ngay khi đang duyệt list. Với hai phiên xong liên tiếp và một phiên đang sạc, bản gốc bỏ sót phiên xong thứ hai. Bản sửa tạo list mới chỉ chứa phiên chưa xong. Test bổ sung kiểm tra cả kết quả và việc giữ nguyên list đầu vào.

Kết quả chạy pytest: 20 test đạt (9 công khai, 11 trường hợp test bổ sung do AI viết).

Lưu ý: Đây là bản tham khảo có AI hỗ trợ, không được ghi là phần AI-0 tự làm. File test_cua_toi.py trong ZIP gốc bị lỗi nén và đã được tạo lại. Tài liệu SRS không có trong ZIP nên câu chữ menu ngoài test công khai và kích thước benchmark chưa đối chiếu được.
