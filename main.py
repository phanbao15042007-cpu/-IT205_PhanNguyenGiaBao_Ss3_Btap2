
for staff_number in range(1,4):
    print(f'Nhân viên thứ {staff_number}');

    staff_id = input('nhập mã nhân viên: ');
    fullname_staff = input('Nhập tên nhân viên: ');
    department = input('Nhập phòng ban công tác: ');

    

    if staff_id == "" or fullname_staff == "":
        print('[Cảnh báo] dữ liệu tên hoặc mã không hợp lệ! hủy bỏ tạo hồ sơ cho nhân viên này.');
        continue;

    print('\n-----------------------------');
    print('    Phiếu Hồ sơ điện tử      ');
    print('-----------------------------');
    print(f' Mã Nhân viên: {staff_id}');
    print(f' Tên Nhân viên: {fullname_staff}');
    print(f' Phòng công tác: {department}');
    print('-----------------------------');

print("\n[HỆ THỐNG] Đã hoàn tất quá trình duyệt và lập hồ sơ cho 3 nhân viên!")