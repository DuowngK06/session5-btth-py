while True:
    so_luong_nhan_vien = int(input("Nhập số lượng nhân viên: "))
    if so_luong_nhan_vien > 0:
        break  # Thoát vòng lặp bắt lỗi nếu nhập đúng
    print("Số lượng phải lớn hơn 0. Vui lòng nhập lại")

for i in range(1, so_luong_nhan_vien + 1):
    print()  
    
    ten_nhan_vien = input("Nhập tên nhân viên: ")
    so_ngay_lam = int(input("Nhập số ngày làm: "))

    if so_ngay_lam < 0 or so_ngay_lam > 22:
        print("Dữ liệu không hợp lệ")
        continue 
        
    if so_ngay_lam == 0:
        print("Nhân viên nghỉ toàn bộ tháng")
        continue
        
    print(f"{ten_nhan_vien}: ", end="")
    
    for j in range(so_ngay_lam):
        print("*", end="")
    print() 

    if so_ngay_lam >= 18:
        print("Làm việc chăm chỉ")
    elif so_ngay_lam < 10:
        print("Làm việc ít")
    else:
        print("Làm việc bình thường")