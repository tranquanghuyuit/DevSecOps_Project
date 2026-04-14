# Sử dụng image Python chính thức
FROM python:3.9-slim

# Tạo và thiết lập thư mục làm việc
WORKDIR /app

# Sao chép file requirements và cài đặt thư viện
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Sao chép mã nguồn từ thư mục 'app/src' vào thư mục làm việc '/app'
# Điều này sẽ đặt main.py trực tiếp vào /app
COPY app/src/ .

# Expose port 5000 để container có thể nhận kết nối
EXPOSE 5000

# Lệnh để chạy ứng dụng
# Gunicorn sẽ tìm đối tượng 'app' trong file 'main.py' tại thư mục làm việc
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "main:app"]





