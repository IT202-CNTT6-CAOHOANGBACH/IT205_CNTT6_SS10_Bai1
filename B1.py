'''
    Phân tích & Thiết kế giải pháp
        Input
            Mã sản phẩm (string).
            Tên sản phẩm (string).
            Số lượng (int, phải > 0).
            Đơn giá (int, phải ≥ 0).
            Lựa chọn menu (int từ 1–5).

        Output
            Bảng chi tiết giỏ hàng.
            Tổng số lượng và tổng tiền.
            Thông báo thêm/cập nhật/xóa thành công hoặc lỗi.

        Giải pháp
            Dùng list để lưu giỏ hàng, mỗi phần tử là [id, name, qty, price].
            Dùng vòng lặp while True để hiển thị menu.
            Kiểm tra dữ liệu đầu vào bằng .isdigit() trước khi chuyển sang int.
            Các thao tác:
                Thêm: nếu ID tồn tại → cộng dồn số lượng, ngược lại thêm mới.
                Cập nhật: tìm ID, nếu có → thay đổi số lượng.
                Xóa: tìm ID, nếu có → xóa khỏi danh sách.
                Xem: in bảng, tính tổng số lượng và tổng tiền.
'''


# Triển khai code
cart_items = [
    ["P001", "Dien thoai iPhone 15", 1, 25000000],
    ["P002", "Op lung Silicon", 2, 150000]
]

while True:
    print('''
=========================================================
            SHOPPEE CART MANAGERMENT SYSTERM            
=========================================================
    1. Xem chi tiết giỏ hảng & Tính tổng tiền
    2. Thêm sản phẩm mới / Cộng dồn số lượng
    3. Cập nhật số lượng của sản phẩm 
    4. Xóa sản phẩm khỏi giỏ hàng
    5. Thoát chương trình
=========================================================
    ''')
    choice = input(">Mời bạn chọn chức năng (1-5): ")

    match choice:
        case "1":
            print("--- CHI TIẾT GIỎ HÀNG ---")
        # Tiêu đề bảng với độ rộng cố định
            print(f"{'STT':<5}{'Mã SP':<10}{'Tên sản phẩm':<25}{'SL':<5}{'Đơn Giá':<15}{'Thành tiền':<15}")
            print("-" * 75)

            total_qty = 0
            total_price = 0
            for index, value in enumerate(cart_items, start=1):
                thanh_tien = value[2] * value[3]
                total_qty += value[2]
                total_price += thanh_tien
                print(f"{index:<5}{value[0]:<10}{value[1]:<25}{value[2]:<5}{value[3]:<15,}{thanh_tien:<15,}")

            print("-" * 75)
            print(f"=> Tổng số lượng sản phẩm: {total_qty}")
            print(f"=> TỔNG TIỀN THANH TOÁN: {total_price:,}đ")
        case "2":
            product_id = input("Mã sản phẩm mới: ")
            product_name = input("Tên sản phẩm: ")
            product_qty = int(input("Nhập số lượng: "))
            product_price = float(input("Nhập đơn giá"))

            if product_qty <= 0:
                print("Số lượng phải > 0")
                continue

            if product_price < 0:
                print("Đơn giá phải >= 0")
                continue

            flag = False
            for i in range(len(cart_items)):
                if(cart_items[i][0] == product_id):
                    print("Mã sản phẩm này đã tồn tại, tiến hành cập nhật!")
                    cart_items[i][2] += product_qty
                    flag = True
                    break
                    
            if(flag == False):
                cart_items.append([product_id, product_name, product_qty, product_price])

        case "3":
            new_product_id = input("Mã sản phẩm mới: ")
            new_product_qty = int(input("Nhập số lượng: "))

            if new_product_qty <= 0:
                print("Số lượng phải > 0!")
                continue

            flag = False
            for i in range(len(cart_items)):
                if(cart_items[i][0] == new_product_id):
                    cart_items[i][2] = new_product_qty
                    print("Đã cập nhật thành công!")
                    flag = True
                    break
            if(flag == False):
                print("Không tìm thấy sản phẩm!")
        case "4":
            delete_product_id = input("Mã sản phẩm muốn xóa: ")
            for i in range(len(cart_items)):
                if(cart_items[i][0] == delete_product_id):
                    cart_items.pop(i)
                    print("Đã cập nhật thành công!")
                    flag = True
                    break
            if(flag == False):
                print("Không tìm thấy sản phẩm!")

        case "5":
            print("Thoát chương trình!...")
            break
        case _:
            print("Lựa chọn không hợp lệ")