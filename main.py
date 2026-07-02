# import thư viện
import random

homPhieu = set()

while True:
    print("==== MENU ====")
    print("Hãy chọn chức năng: ")
    print("1: Thêm SĐT vào hòm phiếu")
    print("2: Xóa SĐT khỏi hòm phiếu")
    print("3: Quay số ngẫu nhiên lấy ra một SĐT trúng thưởng")
    print("4: Thoát chương trình")
    print("Hòm phiếu hiện tại")
    print(homPhieu)

    chon = int(input("Nhập lựa chọn của bạn: "))
    if chon == 1:
        newSDT = input("Nhập SĐT cần thêm: ")
        homPhieu.add(newSDT)
        print(" ✅ Đã thêm")
    elif chon == 2:
        rmSDT = input("Nhập vào SĐT cần xóa: ")
        homPhieu.discard(rmSDT)
        print(" ✅ Đã xóa")
    elif chon == 3:
        trungThuong = random.choice(list(homPhieu))
        print(f"Chúc mừng thuê bao {trungThuong} đã trúng thưởng")
        homPhieu.discard(trungThuong)
    else:
        break