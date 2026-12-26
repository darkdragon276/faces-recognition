# Nhận diện khuôn mặt

Chương trình cho biết người trong ảnh là ai, bằng cách so sánh với những ảnh bạn đã thêm vào trước đó. Ảnh chỉ được xử lý trên máy của bạn, không gửi lên mạng.

Máy cần có Windows 10 hoặc 11 (64-bit), có mạng khi cài đặt và còn trống khoảng 2 GB.

## Bước 1. Cài đặt (chỉ làm một lần)

1. Tải [Python](https://www.python.org/ftp/python/3.11.9/python-3.11.9-amd64.exe) rồi mở file vừa tải. **Đánh dấu vào ô "Add python.exe to PATH"**, sau đó bấm **Install Now**.
2. Trên trang GitHub này, bấm nút **Code** màu xanh, chọn **Download ZIP**.
3. Bấm chuột phải vào file ZIP vừa tải, chọn **Extract All** (Giải nén tất cả).
4. Mở thư mục vừa giải nén, nhấp đúp vào **`setup.bat`** và chờ đến khi hiện chữ `DONE`.

Nếu Windows hiện bảng "Windows protected your PC", bấm **More info**, rồi bấm **Run anyway**.

## Bước 2. Thêm ảnh những người cần nhận diện

1. Chép ảnh vào thư mục `dataset`, đặt tên theo mẫu `Tên_Số`, ví dụ `Danh_1.jpg`, `Danh_2.jpg`, `Nguyễn Lan_1.jpg`.
2. Nhấp đúp vào **`build.bat`** và chờ đến khi hiện số ảnh đã thêm, ví dụ `Database: 4 images`. Lần đầu sẽ lâu hơn và cần có mạng.

Mỗi ảnh chỉ nên có **một khuôn mặt**, nhìn rõ. Mỗi người nên có ít nhất 2 ảnh. Dùng ảnh có đuôi `.jpg`, `.jpeg` hoặc `.png`.

Mỗi khi thêm, thay hoặc xóa ảnh trong `dataset`, hãy chạy lại `build.bat`.

## Bước 3. Nhận diện một ảnh

Kéo ảnh cần kiểm tra và thả vào file **`recognize.bat`**. Kết quả sẽ có dạng:

    Face 1:
      1. Danh Similarity=0.8412 [MATCH]
      2. Danh Similarity=0.7853 [MATCH]
      3. Nguyễn Lan Similarity=0.1279 [UNKNOWN]

- Dòng trên cùng là ảnh giống nhất. Số càng gần 1 thì càng giống.
- `MATCH`: nhiều khả năng đúng là người đó.
- `UNKNOWN`: không đủ giống. Nếu tất cả các dòng đều là `UNKNOWN`, chương trình không nhận ra người này.
- Nếu ảnh có nhiều người, kết quả của từng người nằm ở `Face 1`, `Face 2`...

## Khi gặp lỗi

| Màn hình hiện | Cách xử lý |
|---|---|
| `Python ... was not found` | Mở lại file cài Python. Nếu thấy nút **Uninstall** thì bấm để gỡ. Sau đó cài lại theo Bước 1, nhớ đánh dấu vào ô "Add python.exe to PATH" |
| `Installation failed` | Kiểm tra mạng rồi chạy lại `setup.bat` |
| `The libraries cannot start` | Cài [phần mềm này của Microsoft](https://aka.ms/vs/17/release/vc_redist.x64.exe) rồi chạy lại `setup.bat` |
| `Please run setup.bat first` | Chạy `setup.bat` |
| `Database is empty` hoặc `No images found` | Chép ảnh vào `dataset` rồi chạy `build.bat` |
| `Skip` kèm tên ảnh | Ảnh đó không dùng được. Thay bằng ảnh rõ mặt, chỉ có một người, rồi chạy lại `build.bat` |
| `No face detected` hoặc `Cannot read image` | Dùng ảnh khác rõ mặt hơn, có đuôi `.jpg` hoặc `.png` |
| `Drag a photo and drop it onto recognize.bat` | Kéo ảnh rồi thả vào `recognize.bat`, không nhấp đúp |
