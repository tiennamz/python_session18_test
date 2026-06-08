list_student = [
    {
        'student_id': 'SV001',
        'student_name': 'Nguyen Van A',
        'math': 9.0,
        'physics': 8.5,
        'chemistry': 9.0,
        'avg': 8.83,
        'rank': 'Giỏi'
    },
    {
        'student_id': 'SV002',
        'student_name': 'Tran Thi B',
        'math': 8.5,
        'physics': 7.0,
        'chemistry': 9.0,
        'avg': 8.17,
        'rank': 'Giỏi'
    },
    {
        'student_id': 'SV003',
        'student_name': 'Le Van C',
        'math': 7.0,
        'physics': 7.5,
        'chemistry': 6.5,
        'avg': 7.0,
        'rank': 'Khá'
    },
    {
        'student_id': 'SV004',
        'student_name': 'Pham Thi D',
        'math': 6.5,
        'physics': 8.0,
        'chemistry': 7.0,
        'avg': 7.17,
        'rank': 'Khá'
    },
    {
        'student_id': 'SV005',
        'student_name': 'Hoang Van E',
        'math': 6.0,
        'physics': 7.0,
        'chemistry': 7.5,
        'avg': 6.83,
        'rank': 'Khá'
    },
    {
        'student_id': 'SV006',
        'student_name': 'Vu Thi F',
        'math': 5.5,
        'physics': 6.0,
        'chemistry': 5.0,
        'avg': 5.5,
        'rank': 'Trung bình'
    },
    {
        'student_id': 'SV007',
        'student_name': 'Ngo Van G',
        'math': 6.0,
        'physics': 5.0,
        'chemistry': 6.5,
        'avg': 5.83,
        'rank': 'Trung bình'
    },
    {
        'student_id': 'SV008',
        'student_name': 'Dang Thi H',
        'math': 5.0,
        'physics': 5.5,
        'chemistry': 6.0,
        'avg': 5.5,
        'rank': 'Trung bình'
    },
    {
        'student_id': 'SV009',
        'student_name': 'Bui Van I',
        'math': 4.0,
        'physics': 4.5,
        'chemistry': 3.5,
        'avg': 4.0,
        'rank': 'Yếu'
    },
    {
        'student_id': 'SV010',
        'student_name': 'Do Thi K',
        'math': 3.5,
        'physics': 4.0,
        'chemistry': 3.0,
        'avg': 3.5,
        'rank': 'Yếu'
    }
]

'''
1 Hiển thị danh sách sinh viên

Khi nhân viên đào tạo mở chương
trình, họ cần xem được danh sách
sinh viên hiện có trong hệ thống dưới
dạng bảng dễ quan sát.
Thông tin hiển thị cần bao gồm: mã
sinh viên, họ tên, điểm
Toán, điểm Lý, điểm Hóa,
điểm trung bình và xếp
loại.

'''
def display_student(students):
    if not students:
        print("Danh sách sinh viên đang trống")
        return
    print("---------  DANH SÁCH SINH VIÊN ---------------")
    for student in students:
        print("Mã sinh viên: {student_id:<10} | Tên: {student_name:<15} | Toán: {math:<4.2f} | Vật lý: {physics:<4.2f} | Hóa học: {chemistry:<4.2f} | Điểm trung bình: {avg:<4.2f} | Xếp loại: {rank}".format_map(student))
    print("----------------------------------------------")


'''
2 Tiếp nhận sinh viên

Khi có sinh viên mới được bổ sung
vào lớp học, nhân viên đào tạo cần
thêm sinh viên đó vào danh sách
quản lý.
Chương trình cần cho phép nhập các
thông tin cơ bản của sinh viên (Mã,
tên …).
Sau khi nhập hợp lệ, chương trình tự
động tính điểm trung bình và xác
định xếp loại học lực cho sinh viên.

'''

# hàm tìm index
def find_index_by_id(id_inp, students):
    for index, student in enumerate(students):
        if student['student_id'] == id_inp:
            return index
    return -1

# chuẩn hóa dữ liệu
def standardizate_number(number):
    try:
        number = float(number)
        return True
    except:
        return False

def classify_rank(score):
    if score < 5:
        return "Yếu"
    elif score < 7:
        return "Trung bình"
    elif score < 8:
        return "Khá"
    else:
        return "Giỏi"


def add_student(students):
    
    print("--- Tiếp nhận sinh viên ---")
    id_inp = input("Nhập id sinh viên: ").strip().upper()
    if find_index_by_id(id_inp, students) != -1:
        print("ID đã tồn tại!!!")
        return
    while True:
        name_stu = input("Nhập tên sinh viên: ").strip().title()
        if not name_stu:
            print("Tên không được trống")
        else:
            break
        
    while True:
        math_score = input("Nhập điểm toán: ").strip()
        if standardizate_number(math_score):
            math_score = float(math_score)
            if math_score < 0 or math_score > 10:
                print("Điểm phải từ 0-10")
            else:
                break
        else:
            print("Vui lòng nhập số cho điểm")
        
    while True:
        physics_score = input("Nhập điểm lý: ").strip()
        if standardizate_number(physics_score):
            physics_score = float(physics_score)
            if physics_score < 0 or physics_score > 10:
                print("Điểm phải từ 0-10")
            else:
                break
        else:
            print("Vui lòng nhập số cho điểm")
        
    while True:
        chemistry_score = input("Nhập điểm hóa: ").strip()
        if standardizate_number(chemistry_score):
            chemistry_score = float(chemistry_score)
            if chemistry_score < 0 or chemistry_score > 10:
                print("Điểm phải từ 0-10")
            else:
                break
        else:
            print("Vui lòng nhập số cho điểm")
            
    avg_score = (chemistry_score + math_score + physics_score) / 3
    rank = classify_rank(avg_score)
    
    new_stu = {
        'student_id': id_inp,
        'student_name': name_stu,
        'math': math_score,
        'physics': physics_score,
        'chemistry': chemistry_score,
        'avg': avg_score,
        'rank': rank
        
    }
    students.append(new_stu)
    print(f"Thêm sinh viên {name_stu} thành công!")

'''
3 Cập nhật kết quả học tập

Trong thực tế, điểm của sinh viên có
thể được điều chỉnh sau khi phúc
khảo hoặc cập nhật từ giảng viên.
Nhân viên đào tạo cần nhập mã sinh
viên cần cập nhật. Nếu mã sinh viên
tồn tại, chương trình cho phép nhập
lại điểm Toán, Lý, Hóa.
Sau khi cập nhật điểm, chương trình
phải tự động tính lại điểm trung bình
và xếp loại học lực tương ứng.
Nếu không tìm thấy mã sinh viên,
chương trình cần th
'''
def update_student(students):
    if not students:
        print("Danh sách sinh viên đang trống")
        return
    print("--- Cập nhật kết quả học tập sinh viên ---")
    id_inp = input("Nhập id sinh viên: ").strip().upper()
    index = find_index_by_id(id_inp, students)
    if index == -1:
        print("ID Không tồn tại!!!")
        return

        
    while True:
        math_score = input("Nhập điểm toán: ").strip()
        if standardizate_number(math_score):
            math_score = float(math_score)
            if math_score < 0 or math_score > 10:
                print("Điểm phải từ 0-10")
            else:
                break
        else:
            print("Vui lòng nhập số cho điểm")
        
    while True:
        physics_score = input("Nhập điểm lý: ").strip()
        if standardizate_number(physics_score):
            physics_score = float(physics_score)
            if physics_score < 0 or physics_score > 10:
                print("Điểm phải từ 0-10")
            else:
                break
        else:
            print("Vui lòng nhập số cho điểm")
        
    while True:
        chemistry_score = input("Nhập điểm hóa: ").strip()
        if standardizate_number(chemistry_score):
            chemistry_score = float(chemistry_score)
            if chemistry_score < 0 or chemistry_score > 10:
                print("Điểm phải từ 0-10")
            else:
                break
        else:
            print("Vui lòng nhập số cho điểm")
    avg_score = (chemistry_score + math_score + physics_score) / 3
    rank = classify_rank(avg_score)
        
    students[index]['math'] = math_score
    students[index]['physics'] = physics_score
    students[index]['chemistry'] = chemistry_score
    students[index]['avg'] = avg_score
    students[index]['rank'] = rank
    print(f"Đã cập nhật thành công sinh viên mang mã {id_inp}")


'''
4 Xoá sinh viên Nhập Mã SV. Nếu tồn tại, hỏi xác
nhận "Bạn có chắc muốn xóa?" rồi
thực hiện xóa khỏi danh sách.
'''
def delete_student(students):
    if not students:
        print("Danh sách sinh viên đang trống")
        return
    print("--- Xoá sinh viên ---")
    id_inp = input("Nhập id sinh viên: ").strip().upper()
    index = find_index_by_id(id_inp, students)
    if index == -1:
        print("ID Không tồn tại!!!")
        return

    print(f"Đã tìm thấy sinh viên {students[index]['student_name']}")
    while True:
        confirm = input("Bạn có chắc muốn xóa sinh viên này không(y/n)??? ").strip().lower()

        if confirm == "y":
            students.pop(index)
            print("Đã xóa thành công")
            break
        elif confirm == 'n':
            print("Đã hủy xóa")
            break
        else:
            print("Lựa chọn không hợp lệ!!")
            
            
'''
5 Tìm kiếm sinh viên

Khi cần kiểm tra nhanh thông tin của
một sinh viên, nhân viên đào tạo có
thể tìm kiếm theo mã sinh viên hoặc
theo tên.
Chương trình cần hỗ trợ:
● Tìm chính xác theo mã sinh
viên.
● Tìm gần đúng theo tên sinh
viên.
Kết quả tìm kiếm cần được hiển thị
dưới dạng bảng. Nếu không tìm thấy
sinh viên phù hợp, chương trình cần
thông báo cho người dùng.

'''
def find_infor_student(students):
    if not students:
        print("Danh sách sinh viên đang trống")
        return
    
    search_keyword = input("Nhập thông tin tìm kiếm: ").strip().upper()
    if not search_keyword:
        print("Từ khóa không được để trống")
        
    list_search = []    
    for student in students:
        if search_keyword == student['student_id'] or search_keyword in student['student_name'].upper():
            list_search.append(student)
    
    display_student(list_search)        

'''
6 Thống kê điểm TB
Cuối kỳ, phòng đào tạo cần thống kê
số lượng sinh viên theo từng nhóm
học lực.
Chương trình cần đếm và hiển thị số
lượng sinh viên thuộc các nhóm:
15
● Giỏi
● Khá
● Trung bình
● Yếu
Kết quả thống kê cần rõ ràng, dễ đọc,
phục vụ cho việc lập báo cáo.

'''
def statistic_score(students):
    if not students:
        print("Danh sách sinh viên đang trống")
        return
    count_good = len([student for student in students if student['rank'] == "Giỏi"])
    count_rather = len([student for student in students if student['rank'] == "Khá"])
    count_medium = len([student for student in students if student['rank'] == "Trung bình"])
    count_weak = len([student for student in students if student['rank'] == "Yếu"])

    print("---- Thống kê điểm TB ----")
    print(f"Số học sinh giỏi: {count_good}")
    print(f"Số học sinh khá: {count_rather}")
    print(f"Số học sinh trung bình: {count_medium}")
    print(f"Số học sinh Yếu: {count_weak}")

def main():
    while True:
        choice = input("""
====  Rikkei Education ====                       
1 Hiển thị danh sách sinh viên                       
2 Tiếp nhận sinh viên
3 Cập nhật kết quả học tập                       
4 Xoá sinh viên
5 Tìm kiếm sinh viên
6 Thống kê điểm TB                       
7 Phân loại học lực
8 Thoát 
===========================                  
Mời bạn nhập lựa chọn: """).strip()
        
        if choice.isdigit():
            choice = int(choice)
        else:
            print("Mời bạn nhập số nguyên")
            
        match choice:
            case 1:
                display_student(list_student)    

            case 2:
                add_student(list_student)

            case 3:
                update_student(list_student)
                
            case 4:
                delete_student(list_student)    
            
            case 5:
                find_infor_student(list_student)
            
            case 6:
                statistic_score(list_student)
            
            case 7:
                print("Thoát chương trình")
                break
                
            case _:
                print("Lỗi cú pháp!!!!")    
            
main()        