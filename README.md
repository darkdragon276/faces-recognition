# Nhận diện khuôn mặt

Chương trình cho biết người trong ảnh là ai, bằng cách so sánh với ảnh của những người bạn đã thêm vào trước đó.

Chương trình chạy trên Windows 10 hoặc 11 (64-bit). Ảnh được xử lý ngay trên máy của bạn, không gửi lên mạng.

## Bước 1. Cài đặt (chỉ làm một lần)

Máy cần có kết nối mạng và còn trống khoảng 2 GB.

1. Cài Python. Nếu không chắc máy đã có hay chưa, bạn cứ cài theo hướng dẫn này:
   - Tải [Python 3.11](https://www.python.org/ftp/python/3.11.9/python-3.11.9-amd64.exe) rồi mở file vừa tải.
   - **Đánh dấu vào ô "Add python.exe to PATH"** ở cuối cửa sổ, sau đó bấm **Install Now**.
2. Tải chương trình: trên trang GitHub này, bấm nút **Code** màu xanh, chọn **Download ZIP**.
3. Giải nén: bấm chuột phải vào file ZIP vừa tải, chọn **Extract All** (Giải nén tất cả).
4. Mở thư mục vừa giải nén. Nếu bên trong lại có một thư mục cùng tên thì mở tiếp thư mục đó.
5. Nhấp đúp vào file **`setup.bat`** và chờ vài phút đến khi hiện chữ `DONE`.

Nếu máy không hiện đuôi `.bat`, hãy chọn file có biểu tượng bánh răng. Ở các bước sau cũng vậy.

Nếu Windows hiện bảng cảnh báo "Windows protected your PC", bấm **More info**, rồi bấm **Run anyway**.

## Bước 2. Thêm ảnh những người cần nhận diện

Chép ảnh vào thư mục `dataset` và đặt tên theo mẫu `Tên_Số`. Tên có thể có dấu và khoảng trắng, ví dụ:

    Danh_1.jpg
    Danh_2.jpg
    Nguyễn Lan_1.jpg
    Nguyễn Lan_2.jpg

Nên chọn ảnh như sau:

- Ảnh có đuôi `.jpg`, `.jpeg` hoặc `.png`.
- Mỗi ảnh chỉ có **một khuôn mặt**, nhìn rõ và không quá nhỏ.
- Mỗi người nên có ít nhất 2 ảnh để kết quả chính xác hơn.

Sau đó nhấp đúp vào **`build.bat`**. Khi chạy xong, màn hình hiện số ảnh đã thêm, ví dụ `Database: 4 images`. Nếu số này ít hơn số ảnh bạn đã chép, hãy xem các dòng bắt đầu bằng `Skip` để biết ảnh nào bị bỏ qua, và kiểm tra lại đuôi của các ảnh còn thiếu.

Lần chạy đầu tiên cần có mạng và sẽ lâu hơn, vì chương trình phải tải thêm khoảng 280 MB dữ liệu.

Trong lúc chạy, màn hình có thể hiện vài dòng như `Applied providers` hoặc `FutureWarning`. Đây không phải là lỗi, bạn có thể bỏ qua.

Mỗi khi thêm, thay hoặc xóa ảnh trong `dataset`, bạn cần chạy lại `build.bat`.

## Bước 3. Nhận diện một ảnh

Kéo ảnh cần kiểm tra và thả vào file **`recognize.bat`**. Kết quả sẽ có dạng:

    Face 1:
      1. Danh Similarity=0.8412 [MATCH]
      2. Danh Similarity=0.7853 [MATCH]
      3. Nguyễn Lan Similarity=0.1279 [UNKNOWN]
      4. Nguyễn Lan Similarity=0.1247 [UNKNOWN]

Cách đọc kết quả:

- `Face 1` là khuôn mặt thứ nhất trong ảnh. Nếu ảnh có nhiều người, chương trình hiện thêm `Face 2`, `Face 3`...
- Mỗi dòng bên dưới là một ảnh trong `dataset`. Chương trình chỉ hiện 5 ảnh giống nhất, ảnh giống nhất nằm trên cùng.
- `Similarity` là độ giống nhau. Số càng gần 1 thì hai khuôn mặt càng giống nhau.
- `MATCH` nghĩa là nhiều khả năng đúng là người đó. `UNKNOWN` nghĩa là chưa đủ giống để coi là người đó.
- Nếu tất cả các dòng đều là `UNKNOWN`, chương trình không nhận ra người này.

## Khi gặp lỗi

| Thông báo trên màn hình | Ý nghĩa | Cách xử lý |
|---|---|---|
| `Python 3.11 to 3.14, 64-bit, was not found` | Máy chưa có Python phù hợp, hoặc lúc cài chưa đánh dấu vào ô "Add python.exe to PATH" | Mở lại file cài Python. Nếu có nút **Install Now** thì cài theo Bước 1. Nếu có nút **Modify** thì bấm nút đó, bấm **Next**, đánh dấu vào ô "Add Python to environment variables" rồi bấm **Install** |
| `Installation failed` | Cài đặt chưa thành công | Kiểm tra kết nối mạng rồi chạy lại `setup.bat` |
| `The libraries cannot start` | Máy thiếu một thành phần của Windows | Cài [Microsoft Visual C++](https://aka.ms/vs/17/release/vc_redist.x64.exe) rồi chạy lại `setup.bat` |
| `Please run setup.bat first` | Chương trình chưa được cài đặt | Chạy `setup.bat` |
| `Database is empty` | Chưa có dữ liệu khuôn mặt | Chép ảnh vào `dataset` rồi chạy `build.bat`. Nếu đã làm rồi, xem các dòng `Skip` khi chạy `build.bat` để biết ảnh nào cần thay |
| `No images found` | Thư mục `dataset` không có ảnh nào đuôi `.jpg`, `.jpeg` hoặc `.png` | Chép ảnh vào `dataset` rồi chạy lại `build.bat` |
| `Skip ...: 0 faces` | Không tìm thấy khuôn mặt trong ảnh | Thay bằng ảnh rõ mặt hơn |
| `Skip ...: 2 faces` | Ảnh có nhiều hơn một khuôn mặt | Thay bằng ảnh chỉ có một người |
| `Cannot read image` | Không mở được ảnh | Dùng ảnh khác có đuôi `.jpg` hoặc `.png` |
| `Drag a photo and drop it onto recognize.bat` | Bạn đã nhấp đúp vào `recognize.bat` | Kéo ảnh rồi thả vào file này, không nhấp đúp |
| `No face detected` | Ảnh cần kiểm tra không có khuôn mặt nào | Dùng ảnh rõ mặt hơn |

## Dành cho người biết kỹ thuật

Mở terminal tại thư mục của chương trình rồi chạy:

    venv\Scripts\python build_database.py
    venv\Scripts\python build_database.py --add dataset/Lan_3.jpg
    venv\Scripts\python recognize.py test.jpg --top-k 10 --threshold 0.60

| Tham số | Ý nghĩa |
|---|---|
| `--add` | Thêm các ảnh được liệt kê vào dữ liệu hiện có, không tạo lại từ đầu. Không dùng cho ảnh đã thêm, vì ảnh sẽ bị trùng |
| `--top-k` | Số dòng kết quả cho mỗi khuôn mặt, mặc định là 5 |
| `--threshold` | Độ giống tối thiểu để được tính là `MATCH`, mặc định là 0.50. Tăng lên thì ít nhận nhầm hơn nhưng dễ bỏ sót hơn. Nên thử với ảnh thực tế trước khi chọn |
| `--cpu` | Chỉ dùng CPU, không dùng GPU |

**Linux và macOS:** tạo môi trường bằng hai lệnh dưới đây, sau đó thay `venv\Scripts\python` bằng `venv/bin/python` trong các lệnh ở trên.

    python3 -m venv venv
    venv/bin/python -m pip install -r requirements.txt

**GPU:** nếu máy không có GPU phù hợp, chương trình tự chạy bằng CPU. Để dùng GPU NVIDIA, thay thư viện `onnxruntime`:

    venv\Scripts\python -m pip uninstall onnxruntime
    venv\Scripts\python -m pip install onnxruntime-gpu

**Git:** ảnh trong `dataset/` và dữ liệu khuôn mặt trong `database/` chỉ nằm trên máy của bạn, `.gitignore` đã chặn không cho đưa lên GitHub. Không sửa trực tiếp các file trong `database/`.

Chương trình sử dụng InsightFace (RetinaFace và ArcFace).
