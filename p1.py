# PHẦN 1: CHỈ RA LỖI BẰNG TEST CASE

# Test case 1

# Dữ liệu gửi lên:

# {
#     "student_id": "SV001",
#     "course_id": 1
# }

# Kết quả hiện tại:

# API vẫn tạo thêm một bản ghi đăng ký mới và trả về thông báo đăng ký thành công.

# Kết quả đúng mong muốn:

# API không được tạo bản ghi mới và phải báo lỗi "Học viên đã đăng ký khóa học này".

# Lỗi phát hiện:

# API không kiểm tra học viên đã đăng ký khóa học trước khi thêm dữ liệu mới.


# Test case 2

# Dữ liệu gửi lên:

# {
#     "student_id": "SV002",
#     "course_id": 1
# }

# Kết quả hiện tại:

# API vẫn tạo thêm một bản ghi đăng ký mới và trả về thông báo đăng ký thành công.

# Kết quả đúng mong muốn:

# API phải từ chối đăng ký và báo lỗi "Học viên đã đăng ký khóa học này".

# Lỗi phát hiện:

# Hệ thống cho phép một học viên đăng ký cùng một khóa học nhiều lần, làm dữ liệu đăng ký bị trùng.