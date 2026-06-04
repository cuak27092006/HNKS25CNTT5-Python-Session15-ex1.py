inventory_stock = 100 
total_revenue = 0.0

def menu():
    print("\n========== TECHSTORE MANAGEMENT SYSTEM ==========")
    print("1. Nhập thêm hàng vào kho")
    print("2. Bán hàng (Tính toán hóa đơn)")
    print("3. Xem báo cáo tổng quan")
    print("4. Thoát chương trình")
    print("=================================================")

def add_stock(amount):
    global inventory_stock
    if amount <= 0:
        print("Dữ liệu nhập vào phải lớn hơn 0.")
        return

    inventory_stock += amount
    print(f"Đã nhập thành công {amount} sản phẩm.")
    print(f"Tồn kho hiện tại: {inventory_stock}")

def handle_sale():
    global inventory_stock
    global total_revenue

    print("\n--- BÁN HÀNG ---")

    while True :
        quantity = int(input("Nhập số lượng mua: "))
        if quantity <= 0 :
            print("Dữ liệu nhập vào phải lớn hơn 0.")
        elif quantity > inventory_stock:
            print(f"Lỗi: Không đủ hàng trong kho. Tồn kho hiện tại chỉ còn {inventory_stock}.")
        else:
            break
    while True :
        price = float(input("Nhập đơn giá ($): "))
        if price <= 0 :
            print("Dữ liệu nhập vào phải lớn hơn 0.")
        else:
            break

    subtotal = quantity * price

    discount = 0
    if subtotal >= 1000:
        discount = subtotal * 0.1

    after_discount = subtotal - discount
    vat = after_discount * 0.08
    final_total = after_discount + vat

    print("-> Hóa đơn chi tiết:")
    print(f"Số lượng: {quantity} | Đơn giá: ${price}")
    print(f"Tạm tính: ${subtotal}")
    print(f"Giảm giá (10 %): ${discount}")
    print(f"Thuế VAT (8 %): ${vat}")
    print(f"Tổng thanh toán: ${final_total}")

    inventory_stock -= quantity
    total_revenue += final_total

    print("Đã bán thành công!")
def print_report():

    print("\n--- BÁO CÁO KINH DOANH ---")
    print(f"Tồn kho hiện tại: {inventory_stock} sản phẩm")
    print(f"Tổng doanh thu: ${total_revenue}")
while True:

    menu()

    choice = input("Chọn chức năng (1-4): ")

    match choice:
        case "1":
            index = int(input("mời bạn nhập vào số lượng : "))
            add_stock(index)

        case "2":
            handle_sale()

        case "3":
            print_report()

        case "4":
            print("Cảm ơn bạn đã sử dụng hệ thống!")
            break

        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")