
# PHÂN TÍCH BÀI 3: HỆ THỐNG KIỂM TRA MÃ VẬN ĐƠN J&T EXPRESS

## 1. Phân tích yêu cầu bài toán

### 1.1. Mục tiêu

Xây dựng chương trình J&T Waybill Check CLI nhằm hỗ trợ nhân viên bưu cục kiểm tra mã vận đơn, tính chữ số kiểm tra, tiếp nhận đơn hàng và kiểm tra danh sách mã vận đơn do đối tác cung cấp.

Mã vận đơn có cấu trúc gồm tiền tố JT và 10 chữ số. Chữ số cuối cùng được xác định bằng thuật toán Luhn.

Chương trình sử dụng Python, tổ chức thành hai module nghiệp vụ và giao diện. Các hàm clean, luhn_sum và invalid_codes phải được triển khai bằng đệ quy, không sử dụng vòng lặp.

### 1.2. Quy tắc nghiệp vụ

- Mã vận đơn phải bắt đầu bằng JT.
- Phần số phải gồm chính xác 10 chữ số.
- Mã có thể chứa dấu cách, dấu gạch ngang và chữ thường khi nhập.
- Mã phải vượt qua thuật toán Luhn.
- Không được tiếp nhận mã đã tồn tại.
- Người nhận không được để trống.
- Khi kiểm tra lô mã, phải giữ nguyên thứ tự các mã sai.
- Không in dòng Mã sai nếu tất cả mã đều hợp lệ.

## 2. Phân tích Input và Output

### 2.1. Chức năng 1: Kiểm tra mã vận đơn

Input:
- Lựa chọn 1 để kiểm tra mã.
- Một chuỗi mã vận đơn do người dùng nhập.

Output:
- Mã hợp lệ: Mã JT8402193752 hợp lệ.
- Mã sai chữ số kiểm tra: Mã JT8402193753 sai chữ số kiểm tra.
- Sai định dạng: Lỗi: Mã vận đơn phải gồm JT và 10 chữ số.

Trường hợp đặc biệt:
- Nhập mã có chữ thường, dấu cách hoặc dấu gạch ngang: chương trình chuẩn hóa trước khi kiểm tra.
- Thiếu hoặc thừa chữ số: thông báo sai định dạng.
- Không bắt đầu bằng JT: thông báo sai định dạng.
- Chứa ký tự không phải chữ số trong phần số: thông báo sai định dạng.

### 2.2. Chức năng 1.2: Tính chữ số kiểm tra

Input:
- Lựa chọn 2.
- 9 chữ số đầu của mã vận đơn.

Output:
- Mã đầy đủ gồm JT, 9 chữ số đầu và chữ số kiểm tra.

Ví dụ:
Input: 260455901

Output: Mã đầy đủ: JT2604559019

Trường hợp đặc biệt:
- Nhập ít hơn 9 chữ số: thông báo lỗi.
- Nhập nhiều hơn 9 chữ số: thông báo lỗi.
- Nhập chữ cái hoặc ký tự đặc biệt: thông báo lỗi.

### 2.3. Chức năng 2: Nhận đơn

Input:
- Mã vận đơn.
- Tên người nhận.

Output:
- Nhận đơn thành công.
- Lỗi: Mã vận đơn phải gồm JT và 10 chữ số.
- Mã vận đơn sai chữ số kiểm tra.
- Mã vận đơn đã tồn tại.
- Lỗi: Người nhận không được để trống.

Quy trình:
1. Làm sạch mã vận đơn.
2. Kiểm tra định dạng.
3. Kiểm tra chữ số kiểm tra.
4. Kiểm tra mã đã tồn tại.
5. Kiểm tra tên người nhận.
6. Thêm đơn hàng vào danh sách nếu tất cả điều kiện đều hợp lệ.

### 2.4. Chức năng 3: Kiểm tra lô mã của đối tác

Input:
- Một chuỗi chứa nhiều mã vận đơn, cách nhau bằng dấu phẩy.

Ví dụ:
JT8402193752, JT8402193753, JT1234567897

Output:
Hợp lệ 2/3 mã.
Mã sai: JT8402193753

Trường hợp đặc biệt:
- Chuỗi rỗng: không có mã để kiểm tra.
- Tất cả mã hợp lệ: chỉ in dòng thống kê, không in Mã sai.
- Có nhiều mã sai: giữ nguyên thứ tự xuất hiện.
- Mã có dấu cách và dấu gạch ngang: chuẩn hóa trước khi kiểm tra.

### 2.5. Chức năng 4: Xem đơn đã nhận

Input:
- Danh sách đơn hàng hiện có.

Output:
- Hiển thị mã vận đơn và tên người nhận.
- Nếu danh sách rỗng, hiển thị thông báo chưa có đơn hàng.

### 2.6. Chức năng 5: Thoát

Input:
- Người dùng chọn 5.

Output:
- Hiển thị thông báo đã thoát chương trình.
- Kết thúc chương trình.

## 3. Phân tích các hàm đệ quy

### 3.1. Hàm clean(text)

Chức năng:
Làm sạch chuỗi mã vận đơn bằng cách loại bỏ dấu cách, ký tự khoảng trắng, dấu gạch ngang và chuyển các ký tự còn lại thành chữ hoa.

Trường hợp cơ sở:
if text == "":
    return ""

Khi chuỗi không còn ký tự, hàm trả về chuỗi rỗng và dừng đệ quy.

Bước đệ quy:
1. Lấy ký tự đầu tiên bằng text[0].
2. Nếu ký tự là khoảng trắng hoặc dấu gạch ngang thì bỏ qua.
3. Nếu không, chuyển ký tự thành chữ hoa.
4. Gọi lại clean(text[1:]) để xử lý phần chuỗi còn lại.

Ví dụ:
clean("jt 8402-1937-52")

Kết quả:
JT8402193752

Vì sao dừng:
Mỗi lần gọi hàm, chuỗi giảm đi một ký tự. Khi chuỗi trở thành rỗng, điều kiện cơ sở được kích hoạt.

### 3.2. Hàm luhn_sum(digits, double)

Chức năng:
Tính tổng các chữ số theo thuật toán Luhn bằng đệ quy.

Tham số:
- digits: Chuỗi chữ số cần tính.
- double: Xác định chữ số hiện tại có cần nhân đôi hay không.

Trường hợp cơ sở:
if digits == "":
    return 0

Khi không còn chữ số, trả về 0.

Bước đệ quy:
1. Lấy chữ số cuối cùng bằng digits[-1].
2. Chuyển ký tự thành kiểu số nguyên.
3. Nếu double là True, nhân chữ số với 2.
4. Nếu kết quả lớn hơn 9, trừ đi 9.
5. Cộng kết quả hiện tại với lời gọi đệ quy trên phần chuỗi còn lại.
6. Đảo trạng thái double cho lần gọi tiếp theo.

Công thức:

luhn_sum(digits, double) =
    giá trị chữ số cuối
    + luhn_sum(digits[:-1], not double)

Vì sao dừng:
Mỗi lần gọi hàm loại bỏ một chữ số ở cuối chuỗi. Khi chuỗi rỗng, hàm trả về 0.

### 3.3. Chạy tay luhn_sum("8402193752", False)

Bắt đầu từ chữ số cuối cùng và đi ngược về trái.

| Tầng | Chữ số | double | Phép tính | Giá trị |
|---|---:|---|---|---:|
| 1 | 2 | False | Giữ nguyên | 2 |
| 2 | 5 | True | 5 x 2 - 9 | 1 |
| 3 | 7 | False | Giữ nguyên | 7 |
| 4 | 3 | True | 3 x 2 | 6 |
| 5 | 9 | False | Giữ nguyên | 9 |
| 6 | 1 | True | 1 x 2 | 2 |
| 7 | 2 | False | Giữ nguyên | 2 |
| 8 | 0 | True | 0 x 2 | 0 |
| 9 | 4 | False | Giữ nguyên | 4 |
| 10 | 8 | True | 8 x 2 - 9 | 7 |

Tổng:

2 + 1 + 7 + 6 + 9 + 2 + 2 + 0 + 4 + 7 = 40

Kiểm tra:

40 % 10 = 0

Kết luận:
Mã JT8402193752 hợp lệ.

### 3.4. Hàm invalid_codes(codes)

Chức năng:
Lọc các mã vận đơn không hợp lệ từ danh sách mã đối tác bằng đệ quy.

Trường hợp cơ sở:
if not codes:
    return []

Khi danh sách không còn phần tử, trả về danh sách rỗng.

Bước đệ quy:
1. Lấy mã đầu tiên của danh sách.
2. Làm sạch mã bằng hàm clean().
3. Gọi đệ quy với phần danh sách còn lại.
4. Nếu mã hiện tại không hợp lệ, thêm mã vào kết quả.
5. Nếu mã hợp lệ, bỏ qua mã đó.
6. Trả về danh sách kết quả.

Vì sao dừng:
Mỗi lần gọi hàm, danh sách giảm một phần tử. Khi danh sách rỗng, điều kiện cơ sở được kích hoạt.

Đặc điểm:
Kết quả giữ nguyên thứ tự các mã sai so với dữ liệu ban đầu.

## 4. Phân tích độ phức tạp của clean(text)

Gọi n là số ký tự ban đầu của chuỗi.

Mỗi lần gọi clean(text[1:]), Python tạo một chuỗi mới chứa phần ký tự còn lại.

Số ký tự phải sao chép qua từng tầng:

- Tầng 1: n - 1 ký tự.
- Tầng 2: n - 2 ký tự.
- Tầng 3: n - 3 ký tự.
- ...
- Tầng cuối: 0 ký tự.

Tổng số ký tự được sao chép:

S = (n - 1) + (n - 2) + ... + 1 + 0

Áp dụng công thức tổng cấp số cộng:

S = n(n - 1) / 2

Suy ra:

S = O(n²)

Kết luận:
Độ phức tạp thời gian của clean là O(n²), do mỗi lần cắt chuỗi bằng text[1:] phải tạo chuỗi mới và sao chép các ký tự còn lại.

Độ phức tạp bộ nhớ phụ trợ do các chuỗi con và ngăn xếp đệ quy là O(n²) trong cách triển khai này.

## 5. Phân tích các hàm hỗ trợ

### 5.1. is_valid_format(code)

Kiểm tra:
- Độ dài mã phải bằng 12 ký tự.
- Hai ký tự đầu phải là JT.
- Mười ký tự còn lại phải là chữ số ASCII.

Nếu một điều kiện không đạt, trả về False.

### 5.2. is_valid_code(code)

Thực hiện:
1. Chuẩn hóa mã.
2. Kiểm tra định dạng.
3. Tính tổng Luhn.
4. Kiểm tra tổng chia hết cho 10.

Nếu tổng chia hết cho 10, mã hợp lệ.

### 5.3. calculate_check_digit(first_nine)

Nhận 9 chữ số đầu và tính tổng Luhn với tham số double=True.

Công thức:

check_digit = (10 - total % 10) % 10

Chữ số được nối vào cuối 9 chữ số để tạo thành mã vận đơn hoàn chỉnh.

### 5.4. receive(parcels, code, recipient)

Thực hiện kiểm tra mã, người nhận và mã trùng trước khi thêm đơn vào danh sách.

Danh sách đơn hàng sử dụng cấu trúc dictionary gồm:
- code: Mã vận đơn.
- recipient: Tên người nhận.

### 5.5. make_parcels()

Khởi tạo ba đơn hàng mẫu đã được nhận trước khi chương trình chạy.

### 5.6. non_empty_codes(codes)

Lọc các phần tử rỗng trong danh sách mã bằng đệ quy, tránh tính các phần tử không chứa mã vận đơn vào tổng số mã cần kiểm tra.

## 6. Luồng hoạt động tổng thể

Bước 1: Khởi tạo danh sách đơn hàng bằng make_parcels().

Bước 2: Hiển thị menu chính.

Bước 3: Nhận lựa chọn của người dùng.

Bước 4: Phân nhánh:
- Chọn 1: Kiểm tra mã hoặc tính chữ số kiểm tra.
- Chọn 2: Nhận đơn hàng.
- Chọn 3: Kiểm tra lô mã đối tác.
- Chọn 4: Hiển thị các đơn đã nhận.
- Chọn 5: Thoát chương trình.

Bước 5: Nếu lựa chọn không hợp lệ, hiển thị thông báo và quay lại menu.

Bước 6: Tiếp tục chương trình cho đến khi người dùng chọn 5.

## 7. Kết luận

Chương trình đã áp dụng các kiến thức:
- Xử lý chuỗi trong Python.
- Đệ quy trên chuỗi và danh sách.
- Thuật toán Luhn.
- Danh sách và dictionary.
- Tách module và xây dựng hàm.
- Kiểm tra dữ liệu đầu vào.
- Xây dựng chương trình giao diện dòng lệnh CLI.

Việc tách van_don.py và main.py giúp phân biệt rõ nghiệp vụ với giao diện. Các hàm đệ quy có điều kiện cơ sở và bước thu nhỏ dữ liệu, giúp chương trình xử lý dữ liệu theo đúng yêu cầu đề bài.
