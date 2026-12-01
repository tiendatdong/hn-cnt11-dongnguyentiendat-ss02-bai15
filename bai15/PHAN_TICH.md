# Phản biện mã do AI viết: báo cáo khách hàng thân thiết

# 1. Các bộ dữ liệu thử

Bộ Dữ liệu (buyers, min_orders) Kết quả đúng Kết quả mã AI ban đầu Đúng / Sai Sau khi sửa (hàm 1 / hàm 2)
1 (["KH01", "KH01"], 2) ["KH01"] [] Sai ["KH01"] / ["KH01"]
2 (["KH03", "kh03 "], 1) ["KH03"] [] Sai ["KH03"] / ["KH03"]
3 (["KH09", "KH02", "KH09", "KH02"], 1) ["KH02", "KH09"] ["KH09", "KH02"] Sai ["KH02", "KH09"] / ["KH02", "KH09"]
4 (["KH01", "KH01", " kh01", " kh01"], 1) ["KH01"] ["KH01", " kh01"] Sai ["KH01"] / ["KH01"]
5 (["KH01", "KH02", "KH03"], 2) [] [] Đúng [] / []
6 ([], 2) [] [] Đúng [] / []

Bộ 1 làm lộ lỗi ngưỡng; bộ 2 và 4 làm lộ lỗi chuẩn hóa; bộ 3 làm lộ lỗi thứ tự.

# 2. Các lỗi tìm được

Lỗi Bộ dữ liệu làm lộ lỗi Dòng lệnh gây lỗi Nguyên nhân

1. Sai điều kiện ngưỡng Bộ 1 buyers.count(b) > min_orders Dùng > thay vì >=, khiến khách có đúng số đơn yêu cầu bị loại
2. Không chuẩn hóa mã khách Bộ 2, 4 buyers.count(b) và result.append(b) Không dùng strip() và upper(), nên một khách có thể bị tính thành nhiều mã khác nhau
3. Không sắp xếp kết quả Bộ 3 return result Kết quả giữ thứ tự xuất hiện trong dữ liệu, không sắp xếp tăng dần

Chạy tay lỗi 1
Dữ liệu:
buyers = ["KH01", "KH01"]min_orders = 2

Lần duyệt b buyers.count(b) So sánh với 2 Kết quả
1 KH01 2 2 > 2 sai Không thêm
2 KH01 2 2 > 2 sai Không thêm

Kết quả mã AI: []

Kết quả đúng: ["KH01"]

Nguyên nhân: khách có đúng 2 đơn vẫn phải được nhận quà, vì điều kiện nghiệp vụ là từ 2 đơn trở lên.
Chạy tay lỗi 2
Dữ liệu:
buyers = ["KH03", "kh03 "]min_orders = 1

Mã gốc Số lần xuất hiện Điều kiện count() > 1
KH03 1 Sai
kh03 1 Sai

Kết quả mã AI: []

Kết quả đúng sau chuẩn hóa: ["KH03"]

Nguyên nhân: hai mã thực chất là cùng một khách nhưng chương trình không xóa khoảng trắng và chuyển chữ thường thành chữ hoa.
Chạy tay lỗi 3
Dữ liệu:
buyers = ["KH09", "KH02", "KH09", "KH02"]min_orders = 1

Lần duyệt Mã khách Số đơn Kết quả
1 KH09 2 Thêm KH09
2 KH02 2 Thêm KH02
3 KH09 2 Đã có trong kết quả
4 KH02 2 Đã có trong kết quả

Kết quả mã AI: ["KH09", "KH02"]

Kết quả đúng: ["KH02", "KH09"]

Nguyên nhân: chương trình không sắp xếp danh sách trước khi trả về.

# 3. Độ phức tạp thật của mã AI

Gọi n là số đơn hàng và giả sử có n mã khách khác nhau.

Số lần so sánh của count()

- Mỗi lần gọi count() phải duyệt toàn bộ list.
- Có n lần gọi count().
- Tổng số phép so sánh: \(n \times n = n^2\).
  Với 50.000 đơn:
  \[
  50.000^2 = 2.500.000.000
  \]

Tức khoảng 2,5 tỷ lượt so sánh trong trường hợp này.

Số lần so sánh của in result

Trong trường hợp xấu nhất, nếu nhánh điều kiện được thực hiện với cả n mã khách khác nhau, số phép so sánh là:
\[
0+1+2+\dots+(n-1)=\frac{n(n-1)}{2}
\]

Với 50.000 mã:
\[
\frac{50.000\times49.999}{2}=1.249.975.000
\]

Lưu ý: số phép so sánh này phụ thuộc vào điều kiện count() > min_orders có đúng hay không. Nếu không đúng thì in result không được thực hiện.

Kết luận

- Big-O thời gian: O(n²).
- Bộ nhớ phụ: O(n) vì tạo danh sách result có thể chứa tối đa n phần tử.
- Lời giải thích O(n), O(1) của AI ban đầu là sai.

O(1)
O(log n)
O(n)
O(n log n)
O(n²)
O(2ⁿ)

10203040506050100150200Input size nGrowth

\(O(1):\;\text{1},\quad O(\log_2 n):\;\text{4}\)
\(O(n):\;\text{16},\quad O(n\log_2 n):\;\text{64}\)
\(O(n^2):\;\text{256},\quad O(2^n):\;\text{65,536}\)

View
\(\text{All curves}\)\(O(1)\)\(O(\log_2 n)\)\(O(n)\)\(O(n\log_2 n)\)\(O(n^2)\)\(O(2^n)\)

\(n\)
48163264

Give feedback

Thời gian đo với 50.000 đơn:

Không nên tự điền một con số ước lượng vì thời gian phụ thuộc vào máy tính và phiên bản Python. Chạy chương trình than_thiet.py đã viết ở phần trước, rồi ghi kết quả thực tế:
Python: [ghi phiên bản Python]
Máy: [ghi CPU và RAM]
Hàm loyal_customers: [ghi số giây]
Hàm loyal_customers_fast: [ghi số giây]

Có thể xem phiên bản Python bằng lệnh:
python --version

# 4. Nhật ký giữ – sửa – loại bỏ

Phần trong mã của AI Quyết định Lý do
Vòng lặp for b in buyers Sửa Cần chuẩn hóa mã khách trước khi đếm
buyers.count(b) > min_orders Sửa Dùng >= và đếm trên danh sách đã chuẩn hóa
b not in result và append Giữ một phần Vẫn cần tránh thêm trùng, nhưng phải thêm mã đã chuẩn hóa
Giá trị trả về result Giữ và bổ sung Vẫn trả về list nhưng phải sắp xếp tăng dần
Lời giải thích "O(n), bộ nhớ phụ O(1)" Loại bỏ Phân tích sai vì count(), in result đều có thể duyệt list

# 5. Giải pháp thứ hai

Ý tưởng:

- Chuẩn hóa tất cả mã khách bằng strip().upper().
- Sắp xếp danh sách mã khách.
- Duyệt danh sách đã sắp xếp, đếm số lần xuất hiện liên tiếp của từng mã.
- Nếu số lần xuất hiện lớn hơn hoặc bằng min_orders, thêm mã vào kết quả.
- Không sử dụng set, dict hoặc collections.
  Mã giả:
  Chuẩn hóa và sắp xếp buyers
  Tạo result rỗng
  Đặt i = 0

Trong khi i < số phần tử:
Đặt j = i + 1

    Trong khi j < số phần tử và buyers[j] == buyers[i]:
        Tăng j lên 1

    Nếu j - i >= min_orders:
        Thêm buyers[i] vào result

    Đặt i = j

Trả về result

So sánh hai giải pháp
Tiêu chí Mã AI đã sửa (hàm 1) Giải pháp thứ hai (hàm 2)
Thời gian (Big-O) O(n²) O(n log n)
Bộ nhớ phụ (Big-O) O(n) O(n)
Thời gian đo với 50.000 đơn Ghi theo kết quả chạy thực tế Ghi theo kết quả chạy thực tế
Dễ đọc Dễ hiểu, gần với cách đếm ban đầu Cần hiểu cách sắp xếp và đếm nhóm
Phù hợp với 100 đơn / 50.000 đơn Có thể dùng với 100 đơn; không phù hợp 50.000 đơn Phù hợp cả 100 và 50.000 đơn

Giải pháp chọn cho báo cáo quý và lý do:

Chọn loyal_customers_fast() vì có độ phức tạp O(n log n), nhanh hơn đáng kể so với O(n²) khi dữ liệu tăng lên 50.000 đơn. Hàm vẫn đảm bảo chuẩn hóa mã khách, đếm đúng ngưỡng, sắp xếp kết quả và không thay đổi list đầu vào.
