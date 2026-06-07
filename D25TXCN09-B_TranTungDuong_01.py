FILE_NAME = "data.csv"

def get_classification(diem_tb):
    if diem_tb < 5.0:
        return "Yếu"
    if diem_tb < 7.0:
        return "Trung Bình"
    if diem_tb < 8.0:
        return "Khá"
    return "Giỏi"

def input_valid_score(prompt):
    while True:
        val = input(prompt).strip()
        if val and val.replace('.', '', 1).isdigit():
            score = float(val)
            if 0 <= score <= 10:
                return score
        print("Lỗi: Điểm phải là số thực từ 0 đến 10. Vui lòng nhập lại!")

def sort_by_tb_key(student):
    return (False, -student.get("diem_tb", 0))

def sort_by_name_key(student):
    name_parts = student.get("ten", "").split()
    first_name = name_parts[-1] if name_parts else ""
    return (False, first_name, student.get("ten", ""))

def load_and_display_students(students):
    print("--- [1] DANH SÁCH SINH VIÊN ---")
    
    if not students:
        with open(FILE_NAME, "a+", encoding="utf-8") as f:
            f.seek(0)
            lines = f.readlines()
            for line in lines:
                parts = line.strip().split(',')
                if len(parts) == 7:
                    students.append({
                        "id": parts[0],
                        "ten": parts[1],
                        "diem_toan": float(parts[2]),
                        "diem_ly": float(parts[3]),
                        "diem_hoa": float(parts[4]),
                        "diem_tb": float(parts[5]),
                        "xep_loai": parts[6]
                    })

    if not students:
        print("Danh sách hiện đang trống!")
        return

    # In tiêu đề bảng
    print(f"{'Mã SV':<8} | {'Tên Sinh Viên':<20} | {'Toán':<5} | {'Lý':<5} | {'Hóa':<5} | {'ĐTB':<5} | {'Xếp Loại'}")
    print("-" * 75)
    for st in students:
        print(f"{st['id']:<8} | {st['ten']:<20} | {st['diem_toan']:<5} | {st['diem_ly']:<5} | {st['diem_hoa']:<5} | {st['diem_tb']:<5} | {st['xep_loai']}")

def add_student(students):
    print("--- [2] THÊM SINH VIÊN MỚI ---")
    
    while True:
        sv_id = input("Nhập Mã SV: ").strip().upper()
        if not sv_id:
            print("Mã SV không được để trống!")
            continue
            
        is_exist = False
        for st in students:
            if st["id"] == sv_id:
                is_exist = True
                break
                
        if is_exist:
            print("Lỗi: Mã SV đã tồn tại. Vui lòng nhập mã khác!")
        else:
            break

    sv_name = input("Nhập Tên SV: ").strip()
    
    toan = input_valid_score("Nhập điểm Toán: ")
    ly = input_valid_score("Nhập điểm Lý: ")
    hoa = input_valid_score("Nhập điểm Hóa: ")
    
    diem_tb = round((toan + ly + hoa) / 3, 2)
    xep_loai = get_classification(diem_tb)
    
    students.append({"id": sv_id,"ten": sv_name,"diem_toan": toan,"diem_ly": ly,"diem_hoa": hoa,"diem_tb": diem_tb,"xep_loai": xep_loai})
    print(f"-> Đã thêm thành công sinh viên {sv_name} (ĐTB: {diem_tb})!")

def update_student(students):
    print("--- [3] CẬP NHẬT THÔNG TIN SINH VIÊN ---")
    if not students:
        print("Danh sách trống!")
        return

    search_id = input("Nhập Mã SV cần cập nhật: ").strip().upper()
    
    target_idx = -1
    for i in range(len(students)):
        if students[i]["id"] == search_id:
            target_idx = i
            break
            
    if target_idx == -1:
        print(f"Không tìm thấy sinh viên mang mã {search_id}!")
        return
        
    print(f"Đang cập nhật điểm cho: {students[target_idx]['ten']}")
    
    toan = input_valid_score("Nhập điểm Toán mới: ")
    ly = input_valid_score("Nhập điểm Lý mới: ")
    hoa = input_valid_score("Nhập điểm Hóa mới: ")
    
    diem_tb = round((toan + ly + hoa) / 3, 2)
    xep_loai = get_classification(diem_tb)
    
    students[target_idx]["diem_toan"] = toan
    students[target_idx]["diem_ly"] = ly
    students[target_idx]["diem_hoa"] = hoa
    students[target_idx]["diem_tb"] = diem_tb
    students[target_idx]["xep_loai"] = xep_loai
    
    print("-> Cập nhật thông tin thành công!")

def delete_student(students):
    print("--- [4] XÓA SINH VIÊN ---")
    search_id = input("Nhập Mã SV cần xóa: ").strip().upper()
    
    for i in range(len(students)):
        if students[i]["id"] == search_id:
            confirm = input(f"Bạn có chắc muốn xóa sinh viên {students[i]['ten']} không? (y/n): ").strip().lower()
            if confirm == 'y':
                del students[i]
                print("-> Đã xóa sinh viên thành công!")
            else:
                print("-> Đã hủy thao tác xóa.")
            return
            
    print("Không tìm thấy sinh viên để xóa!")

def search_student(students):
    print("--- [5] TÌM KIẾM SINH VIÊN ---")
    keyword = input("Nhập Tên hoặc Mã SV cần tìm: ").strip().lower()
    
    results = []
    for st in students:
        if keyword in st["ten"].lower() or keyword == st["id"].lower():
            results.append(st)
            
    if results:
        print(f"Tìm thấy {len(results)} kết quả:")
        for st in results:
            print(f"- [{st['id']}] {st['ten']} | ĐTB: {st['diem_tb']} ({st['xep_loai']})")
    else:
        print("Không tìm thấy sinh viên nào khớp với từ khóa!")

def sort_students_menu(students):
    print("--- [6] SẮP XẾP DANH SÁCH ---")
    if not students:
        print("Danh sách trống!")
        return
        
    print("1. Sắp xếp theo Điểm TB giảm dần")
    print("2. Sắp xếp theo Tên tăng dần (A-Z)")
    choice = input("Lựa chọn (1-2): ").strip()
    
    if choice == '1':
        students.sort(key=sort_by_tb_key)
        print("-> Đã sắp xếp theo Điểm TB giảm dần thành công!")
    elif choice == '2':
        students.sort(key=sort_by_name_key)
        print("-> Đã sắp xếp theo Tên tăng dần thành công!")
    else:
        print("Lựa chọn không hợp lệ!")

def statistics_scores(students):
    print("--- [7] THỐNG KÊ ĐIỂM TB ---")
    if not students:
        print("Danh sách trống!")
        return
        
    stats = {"Giỏi": 0, "Khá": 0, "Trung Bình": 0, "Yếu": 0}
    
    for st in students:
        rank = st.get("xep_loai", "")
        if rank in stats:
            stats[rank] += 1
            
    print(f"Tổng số sinh viên: {len(students)}")
    for rank, count in stats.items():
        print(f"- Loại {rank}: {count} sinh viên")

def min_max_students(students):
    print("--- [8] SINH VIÊN CÓ ĐIỂM TB CAO NHẤT / THẤP NHẤT ---")
    if not students:
        print("Danh sách trống!")
        return
        
    max_score = students[0]["diem_tb"]
    min_score = students[0]["diem_tb"]
    
    for st in students:
        if st["diem_tb"] > max_score:
            max_score = st["diem_tb"]
        if st["diem_tb"] < min_score:
            min_score = st["diem_tb"]
            
    print(f"\n[+] Sinh viên ĐTB CAO NHẤT ({max_score}):")
    for st in students:
        if st["diem_tb"] == max_score:
            print(f"  - {st['ten']} ({st['id']})")
            
    print(f"[-] Sinh viên ĐTB THẤP NHẤT ({min_score}):")
    for st in students:
        if st["diem_tb"] == min_score:
            print(f"  - {st['ten']} ({st['id']})")

def print_classification_rules(students):
    print("--- [9] PHÂN LOẠI HỌC LỰC ---")
    print("Tiêu chuẩn áp dụng:")
    print("  - < 5.0      : Yếu")
    print("  - [5.0 - 7.0): Trung Bình")
    print("  - [7.0 - 8.0): Khá")
    print("  - [8.0 - 10] : Giỏi\n")
    
    if not students:
        print("Danh sách trống!")
        return
        
    for st in students:
        print(f"[{st['id']}] {st['ten']:<20} -> ĐTB: {st['diem_tb']:<5} | Xếp loại: {st['xep_loai']}")

def save_and_exit(students):
    with open(FILE_NAME, "w", encoding="utf-8") as f:
        for st in students:
            line = f"{st['id']},{st['ten']},{st['diem_toan']},{st['diem_ly']},{st['diem_hoa']},{st['diem_tb']},{st['xep_loai']}\n"
            f.write(line)
    print(f"\n-> Dữ liệu đã được lưu vào '{FILE_NAME}'. Đóng hệ thống thành công!")

def main():
    student_list = []
    
    while True:
        print("\n============= HỆ THỐNG QUẢN LÝ SINH VIÊN =============")
        print("1. Hiển thị danh sách sinh viên")
        print("2. Thêm mới sinh viên")
        print("3. Cập nhật thông tin sinh viên")
        print("4. Xóa sinh viên")
        print("5. Tìm kiếm sinh viên")
        print("6. Sắp xếp danh sách sinh viên")
        print("7. Thống kê điểm TB")
        print("8. Liệt kê sinh viên có điểm TB cao nhất / thấp nhất")
        print("9. Phân loại học lực sinh viên")
        print("10. Thoát hệ thống")
        print("======================================================")
        
        choice = input("Vui lòng chọn chức năng (1-10): ").strip()
        
        match choice:
            case '1':
                load_and_display_students(student_list)
            case '2':
                add_student(student_list)
            case '3':
                update_student(student_list)
            case '4':
                delete_student(student_list)
            case '5':
                search_student(student_list)
            case '6':
                sort_students_menu(student_list)
            case '7':
                statistics_scores(student_list)
            case '8':
                min_max_students(student_list)
            case '9':
                print_classification_rules(student_list)
            case '10':
                save_and_exit(student_list)
                break
            case _:
                print("Lựa chọn không hợp lệ. Vui lòng nhập số từ 1 đến 10!")

main()