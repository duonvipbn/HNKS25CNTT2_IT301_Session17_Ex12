# Phân tích và thiết kế: công cụ đo số phép so sánh

## 1. Input / Output

`make_data(kind, n, seed=15)` tạo một list kích thước n bằng seed riêng. `count(algorithm, data)` không thay `data`; `growth(algorithm, kind, n)` so sánh số đếm tại n và 2n; `recommend(n)` tổng hợp đề xuất.

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `make_data` | `kind` trong 4 loại, `n` và `seed` | `list[int]` có n phần tử phân biệt | Loại sai: `Loại dữ liệu không hợp lệ: <loại>` |
| `count` | tên thuật toán và một list dữ liệu | `int`: số phép so sánh | Tên sai: `Thuật toán không hợp lệ: <tên>`; list rỗng hoặc 1 phần tử -> 0 |
| `growth` | thuật toán, loại dữ liệu, n | chuỗi `a -> b (×r)` hai chữ số thập phân | n < 2: `Không đủ dữ liệu` |
| `recommend` | kích thước n | 4 chuỗi, đúng thứ tự KINDS | n nhỏ vẫn tạo dữ liệu; hòa ghi theo thứ tự Selection, Bubble, Insertion |

## 2. Quy trình đo từng bước và hàm tương ứng

B1 chuẩn hóa điều kiện đầu vào: `make_data`/`count` kiểm tra loại và tên.

B2 tạo dữ liệu lặp lại: `make_data` dùng `Random(seed)` riêng để xáo trộn, tạo 4 loại bằng thứ tự đã xếp hoặc đảo cặp kề nhau.

B3 chép đầu vào: `count` thực hiện `values = data[:]` rồi chỉ sắp xếp bản chép.

B4 chèn bộ đếm ngay trên các phép so sánh hai phần tử trong từng thuật toán.

B5 tính gấp đôi n và tỉ lệ: `growth` gọi `count` cho n và 2n.

B6 tổng hợp từng loại dữ liệu và kết luận chọn thuật toán ít phép so sánh: `recommend`.

## 3. Hạt giống riêng và bản chép

`make_data` dùng `random.Random(seed)` để không phụ thuộc trạng thái toàn cục của `random`, nên cùng tham số cho cùng list. `count` dùng `values = data[:]` để tránh xếp làm thay đổi dữ liệu trang/shop của người dùng.

## 4. Chạy tay count trên [13, 10, 14]

| Thuật toán | Các phép so sánh theo thứ tự |
|---|---|
| Selection | i=0: 10<13, 14<13 không đổi; i=1: 14<10 không đổi, tổng 3 |
| Bubble | lượt 1: 13>10 đổi, 13>14 không đổi; lượt 2: 13>14 không đổi; tổng 3 |
| Insertion | i=1: 10<13 -> dịch; i=2: 14<13 không đổi -> dừng; tổng 2 |

## 5. Kết luận gửi nhóm

Với n=100, Selection luôn 4950 và không phù hợp dữ liệu đã xếp. Bubble tốt trên dữ liệu gần xếp xong (294) nhưng Insertion tốt hơn (104). Khi đã xếp, Bubble và Insertion đều 99, cả hai có dấu hiệu O(n). Dữ liệu xếp ngược cả ba đạt 4950, cho dấu hiệu O(n²). Growth Insertion gần xếp xong: 104 -> 204 (×1.96), phù hợp gần tuyến tính với dữ liệu cận kề. Selection đã xếp: 4950 -> 19900 (×4.02), rõ dấu hiệu O(n²).

## 6. Bộ dữ liệu thử

Các kết quả chạy thật lấy từ pytest và kịch bản console.

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| `make_data("xáo trộn",100)` hai lần, seed 15 | Hai list bằng nhau và có 100 giá phân biệt | Hai lần bằng nhau; pytest xanh |
| `count("bubble",[7])` | `0` | `0` |
| `count("insertion",[])` | `0` | `0` |
| `count("selection",data)` ba lần; data snapshot | `[4950,4950,4950]`, data không đổi | Đúng; pytest không sửa dữ liệu xanh |
| `count("heap",[3,1,2])` | `Thuật toán không hợp lệ: heap` | `Thuật toán không hợp lệ: heap` |
| `make_data("ngẫu nhiên",5)` | `Loại dữ liệu không hợp lệ: ngẫu nhiên` | `Loại dữ liệu không hợp lệ: ngẫu nhiên` |
| `recommend(100)` | 4 dòng trong kịch bản | Đúng 4 dòng; pytest xanh |
| `growth("bubble","xáo trộn",1)` | `Không đủ dữ liệu` | `Không đủ dữ liệu` |

## 7. Độ phức tạp

| Hàm / thuật toán | Thời gian tốt nhất | Thời gian xấu nhất | Bộ nhớ phụ của bản đếm |
|---|---|---|---|
| Selection | Θ(n²) | Θ(n²) | O(n) cho bản chép |
| Bubble | Θ(n), thêm cờ dừng sớm và n-1 so sánh | Θ(n²) | O(n) |
| Insertion | Θ(n) | Θ(n²) | O(n) |
| `recommend(n)` | Θ(n²) do bốn lần so từng loại dữ liệu | Θ(n²) | O(n) cho từng data và bản chép |
