# Hướng dẫn sử dụng mã nguồn Python tính toán chỉ số chất lượng ảnh
Dưới đây là hướng dẫn chi tiết về môi trường, thư viện sử dụng và cách vận hành mã nguồn để trích xuất các chỉ số MSE, PSNR, SSIM từ các cặp ảnh thực nghiệm.
## Yêu cầu về môi trường và thư viện
Chương trình được thực thi trên môi trường Python 3.x với sự hỗ trợ của các thư viện xử lý ảnh và toán học tiêu chuẩn sau:
- OpenCV (cv2): Dùng để đọc tệp hình ảnh, chuyển đổi không gian màu và xử lý ma trận điểm ảnh.
- NumPy (numpy): Hỗ trợ tính toán ma trận, tính giá trị trung bình và sai số bình phương.
- Scikit-image (skimage.metrics): Cung cấp hàm chuyên dụng structural_similarity để tính toán chỉ số tương đồng cấu trúc SSIM.
## Các bước thực hiện
**Bước 1: Cài đặt các thư viện hỗ trợ (nếu máy tính chưa có)**
- Mở cửa sổ dòng lệnh Command Prompt hoặc PowerShell trên máy tính.
- Nhập dòng lệnh trong tệp "cai_dat_thu_vien.txt" để cài đặt các thư viện cần thiết.
  
**Bước 2: Tạo và lưu tệp mã nguồn Python**
- Mở môi trường lập trình hoặc trình soạn thảo mã nguồn trên máy tính (như VS Code, PyCharm, hoặc IDLE).
- Tạo một tệp (file) mới, sao chép và dán toàn bộ đoạn mã nguồn Python trong tệp "tinh_chi_so_anh.py" vào tệp.
- Lưu tệp lại với định dạng .py vào một thư mục trên máy tính.

**Bước 3: Chuẩn bị và đặt tệp ảnh chung thư mục với mã nguồn**
- Đưa tệp ảnh gốc (ví dụ: anhgoc.jpg) và tệp ảnh sau khi giấu tin (ví dụ: anhstego.jpg) vào cùng một thư mục chứa tệp mã nguồn Python. Việc này giúp chương trình tìm và đọc dữ liệu ảnh chính xác mà không bị lỗi đường dẫn.

**Bước 4: Cấu hình tên tệp ảnh trong đoạn mã nguồn**
- Mở tệp mã nguồn Python lên, tìm đến dòng gọi hàm thực thi ở cuối chương trình:
              evaluate_steganography("anhgoc.jpg", "anhstego.jpg")
- Thay thế chuỗi "anhgoc.jpg" và "anhstego.jpg" bằng tên tệp ảnh thực tế mà bạn dùng để chạy thực nghiệm.

**Bước 5: Chạy chương trình và thu thập kết quả**
- Thực thi tệp mã nguồn Python trên môi trường lập trình (như VS Code, PyCharm hoặc IDLE).
- Chương trình sẽ tự động kiểm tra kích thước ảnh, tính toán sai số, chuyển đổi hệ màu và xuất trực tiếp các giá trị định lượng chính xác gồm MSE, PSNR (dB) và SSIM ra màn hình.
