# phân tích: 
# string trong Python là immutable (bất biến).
# Các phương thức như .strip(), .title(), .upper(), .lower() 
# không sửa chuỗi gốc, mà trả về một chuỗi mới.
# tên chỉ hoa chữ cái đầu capitalize
# code hoa toàn bộ upper

student_name = "  nguYEn vAn a  "
student_code = "  rk-001-python  "
email = "  Student01@GMAIL.COM  "

student_name = student_name.capitalize().strip().title()
student_code = student_code.upper().strip()
email = email.strip()

print("Họ tên:", student_name)
print("Mã học viên:", student_code)
print("Email:", email)