# HỆ THỐNG QUẢN LÝ NHÂN VIÊN (EMPLOYEE MANAGEMENT SYSTEM)

## 1. Giới thiệu

**Employee Management System** là ứng dụng quản lý thông tin nhân viên được xây dựng bằng ngôn ngữ Python, hoạt động trên giao diện dòng lệnh (Command-Line Interface – CLI).

Ứng dụng cho phép người dùng tìm kiếm nhân viên, thêm nhân viên mới, nhập dữ liệu nhân viên từ file CSV bên ngoài và thống kê thông tin nhân sự.

Dự án được thực hiện nhằm áp dụng các kiến thức Python cơ bản vào một bài toán thực tế, đồng thời rèn luyện kỹ năng lập trình theo module, xử lý file, kiểm tra dữ liệu và quản lý thông tin.

## 2. Các chức năng chính

- **Tìm kiếm nhân viên:** Tìm kiếm nhân viên theo họ tên, không phân biệt chữ hoa và chữ thường.
- **Thêm nhân viên:** Thêm thông tin nhân viên mới sau khi kiểm tra tính hợp lệ của dữ liệu.
- **Lưu trữ dữ liệu bằng CSV:** Quản lý và lưu thông tin nhân viên trong file CSV.
- **Nhập dữ liệu từ CSV bên ngoài:** Cho phép nhập nhiều bản ghi nhân viên từ một file CSV khác.
- **Kiểm tra dữ liệu CSV:** Kiểm tra cấu trúc file, các trường bắt buộc, định dạng dữ liệu và bản ghi trùng lặp trước khi nhập.
- **Phát hiện dữ liệu trùng lặp:** Ngăn chặn các bản ghi có họ tên, số điện thoại hoặc email bị trùng.
- **Thống kê nhân viên:** Hiển thị:
  - Tổng số nhân viên.
  - Tuổi của nhân viên lớn tuổi nhất và nhỏ tuổi nhất.
  - Số lượng nhân viên theo từng phòng ban.
  - Thâm niên làm việc lâu nhất.

## 3. Công nghệ sử dụng

- **Ngôn ngữ lập trình:** Python
- **Lưu trữ dữ liệu:** CSV (Comma-Separated Values)
- **Các thư viện Python được sử dụng:**
  - `csv`: Đọc và ghi dữ liệu CSV.
  - `os`: Kiểm tra và xử lý file, thư mục.
  - `re`: Kiểm tra dữ liệu bằng biểu thức chính quy (Regular Expression).
  - `datetime`: Xử lý ngày tháng, tính tuổi và thâm niên làm việc.

## 4. Cấu trúc dự án

```text
cs50p/
│
├── main.py
├── config.py
├── employees.csv
│
├── employee_management.py
├── employee_validation.py
├── employee_reporting.py
├── employee_import.py
└── external_file_reader.py
```

### Mô tả các module

| File | Chức năng |
|---|---|
| `main.py` | File chạy chính, quản lý luồng hoạt động và hiển thị menu chương trình. |
| `config.py` | Lưu trữ các cấu hình dùng chung như tên file CSV, danh sách trường dữ liệu và danh sách phòng ban. |
| `employee_management.py` | Quản lý dữ liệu nhân viên: khởi tạo, đọc, lưu, tìm kiếm và thêm nhân viên. |
| `employee_validation.py` | Kiểm tra tính hợp lệ của thông tin nhân viên và kiểm tra các trường dữ liệu không được trùng lặp. |
| `employee_reporting.py` | Tính toán và hiển thị các thông tin thống kê nhân viên. |
| `employee_import.py` | Xử lý việc nhập dữ liệu nhân viên từ file CSV bên ngoài và kiểm tra trùng lặp. |
| `external_file_reader.py` | Đọc và kiểm tra tính hợp lệ của file CSV bên ngoài trước khi nhập dữ liệu. |
| `employees.csv` | File lưu trữ thông tin nhân viên. |

## 5. Cấu trúc dữ liệu nhân viên

Mỗi nhân viên được quản lý thông qua các trường thông tin sau:

| Trường dữ liệu | Mô tả | Yêu cầu |
|---|---|---|
| `full_name` | Họ và tên nhân viên | Bắt buộc |
| `phone` | Số điện thoại | Không bắt buộc |
| `email` | Địa chỉ email | Không bắt buộc |
| `date_of_birth` | Ngày sinh (YYYYMMDD) | Bắt buộc |
| `department` | Phòng ban | Bắt buộc |
| `job_title` | Chức danh công việc | Bắt buộc |
| `join_date` | Ngày bắt đầu làm việc (YYYYMMDD) | Bắt buộc |

## 6. Quy tắc kiểm tra dữ liệu

Chương trình thực hiện kiểm tra dữ liệu nhằm đảm bảo tính hợp lệ và nhất quán của thông tin nhân viên.

- Họ tên không được để trống.
- Số điện thoại phải có 10 chữ số và bắt đầu bằng số `0`.
- Email phải đúng định dạng và sử dụng tên miền `.global` hoặc `.tech`.
- Ngày sinh và ngày vào làm phải đúng định dạng `YYYYMMDD` và là ngày hợp lệ.
- Phòng ban phải thuộc danh sách phòng ban được định nghĩa trước.
- Chức danh công việc không được để trống.
- Không cho phép trùng họ tên, số điện thoại và email.
- Người dùng có thể nhập `exit` để hủy thao tác nhập thông tin.
- Người dùng có thể nhập `skip` đối với các trường không bắt buộc là số điện thoại và email.

### Danh sách phòng ban được hỗ trợ

- HR
- IT
- Accounting
- Marketing
- Sales
- Product Development

## 7. Chức năng nhập dữ liệu từ file CSV bên ngoài

Chương trình hỗ trợ nhập nhiều bản ghi nhân viên từ một file CSV bên ngoài vào hệ thống.

Trước khi thực hiện nhập dữ liệu, chương trình tiến hành các bước kiểm tra:

1. Kiểm tra file có tồn tại hay không.
2. Kiểm tra phần mở rộng của file có phải `.csv` hay không.
3. Kiểm tra tên và thứ tự các cột trong file CSV.
4. Kiểm tra các trường thông tin bắt buộc.
5. Kiểm tra định dạng số điện thoại và email.
6. Kiểm tra định dạng ngày tháng.
7. Kiểm tra tính hợp lệ của phòng ban.
8. Phát hiện các bản ghi trùng lặp trong chính file CSV được nhập.
9. Kiểm tra trùng lặp giữa dữ liệu nhập vào và dữ liệu nhân viên hiện có trong hệ thống.

**Lưu ý:** Nếu phát hiện lỗi dữ liệu hoặc bản ghi trùng lặp, thao tác nhập dữ liệu sẽ bị từ chối. Dữ liệu chỉ được thêm vào file CSV chính sau khi vượt qua tất cả các bước kiểm tra.

File CSV bên ngoài cần sử dụng cùng tên cột và thứ tự cột với cấu trúc dữ liệu nhân viên của hệ thống.

## 8. Cài đặt và khởi chạy chương trình

### Yêu cầu hệ thống

- Đã cài đặt Python 3.8.

### Bước 1: Tải mã nguồn

Tải project về máy tính và giải nén vào thư mục mong muốn.

### Bước 2: Mở thư mục dự án

Mở thư mục chứa mã nguồn bằng Visual Studio Code hoặc trình soạn thảo bất kỳ.

### Bước 3: Kiểm tra thư viện

Dự án chỉ sử dụng các thư viện có sẵn trong Python Standard Library nên không yêu cầu cài đặt thêm thư viện bên ngoài.

### Bước 4: Khởi chạy chương trình

Mở Terminal tại thư mục dự án và chạy lệnh tương ứng với hệ điều hành:
- Windows:
  python main.py
  
- macOS / Linux:
  python3 main.py

## 9. Hướng dẫn sử dụng

Sau khi khởi chạy, chương trình hiển thị menu chính:

```text
========== MAIN MENU ==========
1. Search employee
2. Add employee
3. Import employees from CSV
4. Exit
===============================
```

**Chức năng 1 – Search Employee (Tìm kiếm nhân viên)**

Nhập họ tên nhân viên cần tìm kiếm. Chương trình sẽ hiển thị các thông tin tương ứng nếu tìm thấy kết quả.

**Chức năng 2 – Add Employee (Thêm nhân viên)**

Nhập thông tin nhân viên mới. Chương trình kiểm tra tính hợp lệ của từng trường dữ liệu trước khi lưu vào hệ thống.

**Chức năng 3 – Import Employees from CSV (Nhập nhân viên từ CSV)**

Nhập đường dẫn đến file CSV bên ngoài. Chương trình kiểm tra cấu trúc file và dữ liệu nhân viên trước khi thực hiện nhập.

**Chức năng 4 – Exit (Thoát chương trình)**

Kết thúc và thoát khỏi ứng dụng.

## 10. Mục tiêu và kiến thức áp dụng

Thông qua dự án, các kiến thức và kỹ thuật lập trình Python được áp dụng bao gồm:

- Xây dựng và sử dụng hàm.
- Lập trình theo module (Modular Programming).
- Nguyên lý đơn nhiệm (Single Responsibility Principle – SRP).
- Sử dụng List và Dictionary.
- Đọc và ghi file.
- Xử lý dữ liệu CSV.
- Xử lý ngoại lệ (Exception Handling).
- Biểu thức chính quy (Regular Expression).
- Kiểm tra tính hợp lệ và phát hiện dữ liệu trùng lặp.
- Quản lý module và import trong Python.
- Tách biệt xử lý dữ liệu và tương tác với người dùng.

---

**Tên dự án:** Employee Management System  
**Ngôn ngữ:** Python  
**Loại ứng dụng:** Giao diện dòng lệnh (CLI)