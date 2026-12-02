# Phân tích và thiết kế: báo cáo chi tiêu theo cây danh mục

## 1. Input / Output

| Hàm | Input | Output |
|---|---|---|
| `category_total(category)` | Tuple `(tên, list phần tử)`; phần tử là số tiền hoặc tuple danh mục con | Một số nguyên là tổng của toàn cây. Số âm được cộng bình thường nên hoàn tiền làm giảm tổng. Danh mục rỗng trả 0. |
| `report_lines(category, level=0)` | Một danh mục và cấp thụt lề | List chuỗi. Mỗi danh mục có một dòng, 2 dấu cách cho mỗi cấp. Cha đứng trước con. |
| `find_path(category, name)` | Một danh mục và tên cần tìm | Chuỗi đường dẫn từ gốc đến danh mục đầu tiên có tên sau `normalize` trùng nhau; không thấy trả `None`. |
| `category_report(category)` | Một danh mục | Chuỗi báo cáo, các dòng nối bằng `\\n`. |

Bẫy:
- Hoàn tiền: `45000 + 30000 - 30000 = 45000`.
- Danh mục rỗng: tổng 0 và vẫn có dòng.
- Tên tìm kiếm được chuẩn hóa bằng `normalize`, nên `" xe  ÔM "` tìm được `Xe ôm`.
- Tên trùng: duyệt depth-first theo đúng thứ tự list nên lấy nhánh xuất hiện trước.
- Cây sâu 300 cấp: đệ quy tối đa 300 cấp, nằm trong giới hạn của bài.

## 2. Ba câu hỏi kiểm tra; độ sâu call stack

| Hàm | Cơ sở | Phần ghép | Tiến về cơ sở | Độ sâu lớn nhất |
|---|---|---|---|---|
| `category_total` | Danh mục không có phần tử: tổng 0 | Số tiền cộng trực tiếp; danh mục con cộng bằng lời gọi đệ quy | Mỗi lời gọi xử lý một danh mục con ở cấp sâu hơn | 300 |
| `report_lines` | Mỗi lời gọi luôn tạo dòng cho danh mục hiện tại | Ghép dòng hiện tại với các dòng của danh mục con | `level + 1` và đi xuống từng danh mục con | 300 |
| `find_path` | Tìm thấy ngay ở danh mục hiện tại trả tên; không có con phù hợp thì trả `None` | Khi con tìm thấy, thêm tên cha vào trước kết quả con | Mỗi lời gọi đi xuống một danh mục con | 300 |
| `category_report` | Không đệ quy | Gọi `report_lines` rồi nối các dòng | Không có | 0 |

Ba câu hỏi Lesson 01 cho các hàm đệ quy:
1. Có trường hợp cơ sở chưa? Có.
2. Có ghép kết quả của bài toán nhỏ để thành bài toán hiện tại chưa? Có.
3. Mỗi lời gọi có tiến gần trường hợp cơ sở không? Có, vì đi xuống một danh mục con và độ sâu tăng dần.

## 3. Cây danh mục tháng 6 và thứ tự lời gọi report_lines

Cây:

```
Tháng 6
├── Ăn uống
│   └── Cà phê
├── Di chuyển
│   ├── Xe ôm
│   └── Xăng
├── Hóa đơn
└── Giải trí
```

Thứ tự gọi `report_lines`:

1. `report_lines(Tháng 6, 0)`
2. `report_lines(Ăn uống, 1)`
3. `report_lines(Cà phê, 2)`
4. `report_lines(Di chuyển, 1)`
5. `report_lines(Xe ôm, 2)`
6. `report_lines(Xăng, 2)`
7. `report_lines(Hóa đơn, 1)`
8. `report_lines(Giải trí, 1)`

Thứ tự này chính là thứ tự dòng báo cáo vì mỗi lời gọi thêm dòng của danh mục hiện tại trước, sau đó duyệt các danh mục con từ trái sang phải theo list. Đây là duyệt depth-first theo thứ tự trước.

## 4. Giá trị trả về của find_path được truyền lên

Nếu danh mục hiện tại trùng tên, hàm trả ngay tên danh mục. Nếu một danh mục con trả về chuỗi đường dẫn, tầng cha nhận chuỗi đó, nối tên của mình vào trước rồi trả tiếp lên trên.

Nếu không có nhánh nào tìm thấy, mọi tầng nhận `None` từ con và tiếp tục kiểm tra các con khác. Khi tất cả đều `None`, tầng hiện tại cũng trả `None`.

Ví dụ tìm `phí`:

```
Gốc
├── A
│   └── Phí
└── Phí
```

`Phí` đầu tiên trả `Phí` → `A` trả `A > Phí` → `Gốc` trả `Gốc > A > Phí`. Nhánh thứ hai không cần duyệt.

## 5. Độ phức tạp

Gọi N là tổng số phần tử gồm cả số tiền và danh mục con, D là số cấp lớn nhất.

| Hàm | Thời gian | Bộ nhớ kể cả call stack |
|---|---|---|
| `category_total` | O(N) | O(D) |
| `report_lines` | O(ND) trong trường hợp xấu | O(D + N) do stack và list kết quả |
| `find_path` | O(N) | O(D) |
| `category_report` | O(ND) | O(D + N) |

`report_lines` gọi `category_total` tại mỗi danh mục. Vì vậy cùng một danh mục con có thể bị cộng lại nhiều lần. Với cây sâu D cấp, một số phần tử có thể xuất hiện trong tổng của khoảng D danh mục cha. Tổng số lần cộng trong trường hợp xấu là O(ND).

Cách giảm: tính tổng từng danh mục một lần rồi lưu kết quả tạm thời, hoặc dùng một lần duyệt cây để vừa tính tổng vừa tạo báo cáo. Khi đó có thể đưa phần tính tổng về O(N).

## 6. Kết quả chạy thử

```
Tháng 6: 985.000đ
  Ăn uống: 250.000đ
    Cà phê: 45.000đ
  Di chuyển: 165.000đ
    Xe ôm: 65.000đ
    Xăng: 100.000đ
  Hóa đơn: 570.000đ
  Giải trí: 0đ
Tháng 6 > Di chuyển > Xe ôm
Tháng 6 > Ăn uống > Cà phê
None
```

## Nghiên cứu mở rộng

### JSON và module json

JSON là định dạng trao đổi dữ liệu dạng văn bản. Với cây danh mục, có thể dùng JSON object với hai khóa `"name"` và `"items"`. `"items"` có thể chứa số hoặc các object con, nên dữ liệu lồng nhau được biểu diễn tự nhiên.

`json.loads()` nhận chuỗi JSON và chuyển thành dữ liệu Python. Object JSON thành `dict`, array JSON thành `list`, số thành `int` hoặc `float`.

`json.dumps()` làm chiều ngược lại: chuyển dữ liệu Python thành chuỗi JSON.

JSON không có kiểu tuple. Khi một tuple Python được `json.dumps()`, nó được biểu diễn như JSON array và khi `json.loads()` lại thì nhận `list`, không nhận tuple. Vì vậy trong bài nghiên cứu cần tự đổi từng object JSON thành dạng tuple `(name, list)` bằng hàm đệ quy.

### Chuỗi JSON tháng 7 và chuyển đổi

`nghien_cuu.py` chứa chuỗi JSON của cây tháng 7. Sau `json.loads()`, hàm `json_to_category()` đi qua từng phần tử trong `items`: nếu là `dict` thì gọi lại chính nó, nếu là số thì giữ nguyên. Kết quả là dữ liệu đúng dạng tuple/list mà `category_report()` đang sử dụng.

Báo cáo tháng 7 in ra:

```
Tháng 7: 1.245.000đ
  Ăn uống: 210.000đ
    Cà phê: 60.000đ
  Di chuyển: 195.000đ
    Xe ôm: 75.000đ
    Xăng: 120.000đ
  Hóa đơn: 430.000đ
  Giải trí: 0đ
```

Nguồn đã đọc:

1. Python Documentation, module `json`: https://docs.python.org/3/library/json.html
2. Python Tutorial, Input and Output: https://docs.python.org/3/tutorial/inputoutput.html

Nội dung tham khảo chính: `json.loads()` dùng để giải mã chuỗi JSON thành dữ liệu Python; `json.dumps()` dùng để tuần tự hóa dữ liệu Python thành chuỗi JSON; JSON object/array tương ứng với `dict`/`list` trong Python.
