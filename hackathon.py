products = []

def vat_product(price, quantity, voucher):
    return round(((price * quantity) - voucher) *1,1)

def find_product_by_id(product_id):
    for product in products:
        if product[product_id] != product_id:
            return -1

def find_product_by_id(product_id):
    for product in products:
        if product["product_id"] == product_id:
            return product
    return False

def rank_product(product_total):
    if product_total > 15_000_000:
        return "cao cấp"
    elif 5_000_000 <= product_total < 15_000_000:
        return "Vừa"
    elif 1_000_000 <= product_total < 5_000_000:
        return "Lớn"
    else:
        return "nhỏ"
    
def display_product(product):
    if len(products) == 0:
        print("danh sách rỗng")
        return
    for product in products:
        print(f"{product['product_id']} - {product['product_name']} - {product['product_price']} - {product['product_quantity']} - {product['product_voucher']} - {product['product_total']} - {product['product_rank']}")

def add_product(product):
    while True:
        product_id = input("nhập mã sản phẩm thêm: ").strip().upper()
        if product_id == "":
            print("không được để trống")
            continue
        if find_product_by_id(product_id):
            print("mã sản phẩm đã tồn tại")
            continue
        break
    while True:
        name = input("nhập tên sản phẩm: ")
        if name == "":
            print("không được để trống tên sp: ")
        else:
            break
    price = int(input("nhập giá tiền: "))
    quantity = int(input("nhập số lg: "))
    voucher = int(input("nhập tiền giảm giá: "))
    vat = vat_product(price, quantity, voucher)
    rank = rank_product(vat)
    product = {
        "product_id" : product_id,
        "product_name" : name,
        "product_price" : price,
        "product_quantity" : quantity,
        "product_voucher": voucher,
        "product_total": vat,
        "product_rank": rank
    }
    products.append(product)
    print("thêm thành công")

def update_product(product):
    if len(products) == 0:
        print("danh sách sản phẩm trống")
        return
    while True:
        product_id = input("nhập mã sản phẩm thêm: ").strip().upper()
        if product_id == "":
            print("không được để trống")
            continue
        break
    product = find_product_by_id(product_id)
    if not product:
        print("không tìm thấy sp")
        return
    print("nhập thông tin mới")
    product['price'] = int(input("nhập giá tiền: "))
    product['quantity'] = int(input("nhập số lg: "))
    product['voucher'] = int(input("nhập tiền giảm giá: "))
    product['vat'] = vat_product(product['price'], product['quantity'], product['voucher'])
    product['rank'] = rank_product(product['vat'])
    print("cập nhật thành công")

def delete_product(product):
    if len(products) == 0:
        print("danh sách sản phẩm trống")
        return
    while True:
        product_id = input("nhập mã sản phẩm thêm: ").strip().upper()
        if product_id == "":
            print("không được để trống")
            continue
        break
    product = find_product_by_id(product_id)
    if not product:
        print("không tìm thấy sp")
        return
    sure = input("Bạn có chắc muốn xóa C/K: ").upper()
    if sure == "C":
        products.remove(product)
        print("xoá sp thành công")
    else:
        print("huỷ xoá")

def find_product(product):
    if len(products) == 0:
        print("danh sách sản phẩm trống")
        return
    print("1. tìm theo mã")
    print("2. tìm theo tên sp")
    choose = input("nhập cách tìm: ")
    if choose == "1":
        while True:
            product_id = input("nhập id sp cần tìm: ").strip().upper()
            if product_id == "":
                print("không được để trống mã")
                continue
            break
        product = find_product_by_id(product_id)
        if not product:
            print("không tìm thấy sp")
        else:
            print(product)
    elif choose == "2":
        find_name = input("nhập tên cần tìm: ")
        found = None
        for find_name in product["name"].lower():
            print(product)
            found = find_name
        if not found:
            print("không tìm thấy sp")
    else:
        print("lựa chọn không hợp lệ")
if __name__ == "__main__":
    while True:
        print("""
        quản lý hoá đơn
        1. Hiển thị danh sách hóa đơn
        2. Lập hóa đơn mới tại quầy
        3. Cập nhật thông tin hóa đơn
        4. Hủy hóa đơn lỗi
        5. Tìm kiếm hóa đơn
        6. Thống kê phân loại doanh thu
        7. thoát
        """)
        choice = input("mời bạn nhập lựa chọn từ 1 - 7: ")
        match choice:
            case "1":
                display_product(products)
            case "2":
                add_product(products)
            case "3":
                update_product(products)
            case "4":
                delete_product(products)
            case "5":
                find_product(products)
            case "7":
                print("thoát chương trình")
                break
            case _:
                print("lựa chọn không hợp lệ")
                break


