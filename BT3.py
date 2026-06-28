# PHẦN 1: BÁO CÁO PHÂN TÍCH
# Input của bài toán:

# Danh sách sinh viên hiện có trong hệ thống (dạng mảng các đối tượng/dictionary), mỗi sinh viên gồm các thông tin: id, name, và status.

# Output mong muốn:

# Một phản hồi dạng JSON chứa message thông báo và data là danh sách các sinh viên có trạng thái đang học. Nếu không có sinh viên nào, data sẽ là một mảng rỗng [].

# Điều kiện xác định sinh viên đang học:

# Sinh viên có thuộc tính status bằng giá trị "active".

# Các bước xử lý API GET /students/active:

# Bước 1: Tiếp nhận HTTP GET Request từ phía Frontend gửi đến endpoint /students/active.

# Bước 2: Khởi tạo một danh sách rỗng (ví dụ: active_students = []) để lưu trữ kết quả lọc.

# Bước 3: Duyệt qua từng sinh viên trong danh sách dữ liệu gốc (students). Nếu sinh viên nào có status == "active", thêm sinh viên đó vào danh sách active_students.

# Bước 4: Kiểm tra danh sách sau khi lọc:

# Nếu danh sách trống (len(active_students) == 0), trả về JSON có "message": "Không có sinh viên đang học" và "data": [].

# Nếu có dữ liệu, trả về JSON có "message": "Danh sách sinh viên đang học" và "data": active_students.

from fastapi import FastAPI

app = FastAPI()

# 1. Khởi tạo dữ liệu giả lập ban đầu theo yêu cầu bối cảnh
students = [
    {"id": 1, "name": "An", "status": "active"},
    {"id": 2, "name": "Binh", "status": "inactive"},
    {"id": 3, "name": "Cuong", "status": "active"},
    {"id": 4, "name": "Dung", "status": "pending"}
]

# 2. Định nghĩa API endpoint lấy danh sách sinh viên đang học
@app.get("/students/active", tags=["Quản lý Sinh viên"])
def get_active_students():
    # Sử dụng List Comprehension để lọc nhanh các sinh viên có status là "active"
    active_list = [student for student in students if student["status"] == "active"]
    
    # 3. Xử lý ràng buộc khi không tìm thấy dữ liệu phù hợp
    if not active_list:
        return {
            "message": "Không có sinh viên đang học",
            "data": []
        }
        
    # 4. Trả về cấu trúc dữ liệu chuẩn khi có kết quả thành công
    return {
        "message": "Danh sách sinh viên đang học",
        "data": active_list
    }