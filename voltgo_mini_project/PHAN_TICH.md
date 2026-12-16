# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

> Bản tham khảo có AI hỗ trợ, chưa xác nhận phù hợp quy định AI-0.

- **Họ tên:** (điền thông tin của bạn)
- **Lớp:** (điền lớp)
- **Link repository:** (điền sau khi tạo repository)
- **Máy đo và Python:** Intel Xeon Platinum 8573C, Linux x86_64, Python 3.13.5 (môi trường chạy của AI, không phải máy cá nhân).

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng xe chờ | LinkedQueue | enqueue/dequeue O(1) | FIFO, có head/tail | list pop(0) O(n) |
| Gọi xe ưu tiên/thường | Hai LinkedQueue và biến đếm | gọi O(1) | Giữ thứ tự mỗi hàng và giới hạn 3 xe ưu tiên | Một hàng chung khó điều phối |
| Xe rời hàng chờ | Duyệt node LinkedQueue | O(n) | Nối lại node trước và sau | Sao chép cả hàng tốn bộ nhớ |
| Lịch sạc | list và hai LinkedStack | huỷ O(n), undo/redo O(n) xấu nhất | Khôi phục đúng vị trí; LIFO cho lịch sử | Một stack không lưu được thao tác làm lại |
| 5 xe vừa gọi | deque(maxlen=5) | append O(1) | Tự bỏ xe cũ nhất | list cần xoá đầu |
| Tính tiền theo bậc | Đệ quy theo bảng giá | O(b²) nếu tính chi phí cắt list ở mỗi tầng, b là số bậc | Mỗi lời gọi xử lý một bậc | Vòng lặp không đáp ứng yêu cầu đệ quy |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do |
|---|---|---|
| LinkedQueue.enqueue | O(1) | Gắn node sau tail |
| LinkedQueue.dequeue | O(1) | Chuyển head sang node kế |
| LinkedQueue.roi_hang | O(n) | Có thể duyệt hết hàng |
| LichSac.huy_lich | O(n) | Tìm và dịch các phần tử sau vị trí xoá |
| LichSac.hoan_tac (thao tác huỷ) | O(n) | Chèn biển số tại vị trí cũ |
| TramSac.xe_den | O(n) | Kiểm tra trùng cả hai hàng |
| TramSac.goi_xe | O(1) | Chọn hàng và lấy head |

## 3. Số đo hiệu năng

Kết quả thực đo trong môi trường AI, đơn vị ms (n là kích thước hàng):

```text
n          list       LinkedQueue    deque
10000       8.5              1.7      0.4
20000      68.8              2.8      1.6
40000     278.8             11.1      1.1
```

Khi n gấp đôi, list tăng khoảng 8,1 và 4,1 lần, LinkedQueue tăng khoảng 1,6 và 4 lần; deque dao động do thời gian chạy rất ngắn. Về lý thuyết, lấy hết list bằng pop(0) là O(n²), còn LinkedQueue và deque là O(n). VoltGo dùng LinkedQueue cho hàng chờ theo yêu cầu bài, deque cho lịch sử 5 xe. Cần đo lại trên máy cá nhân trước khi nộp.

## 4. Phân tích mã do AI sinh

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
|---|---|---|---|
| ai_tong_kwh | Đúng | O(n) | Cộng kWh từng phiên |
| ai_bo_phien_xong | Sai | O(n²) | Xoá ngay khi duyệt, bỏ sót phần tử kề nhau, thay đổi đầu vào |
| ai_dem_luot | Đúng nhưng chậm | O(n²) | Tạo danh sách mã và count nhiều lần; bản dem_luot dùng dict O(n) trung bình |
