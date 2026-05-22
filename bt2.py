for employee_number in range (1,4):
    working_days = int(input("nhap ngay cong"))
    if working_days == 0:
        print("cảnh báo nv nghỉ cả tháng")
        continue
    bonus_amouny = working_days * 200000
    print(f"đã gửi email : chúc mừng nhân đc {bonus_amouny}")