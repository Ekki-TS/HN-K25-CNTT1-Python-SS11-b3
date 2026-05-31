product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 15
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 10
    }
]

while True:
    # output: hiển thị menu chính
    print("\n===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Thêm sản phẩm mới")
    print("3. Cập nhật thông tin sản phẩm")
    print("4. Xóa sản phẩm theo mã")
    print("5. Thoát chương trình")

    # input: lựa chọn chức năng
    choice = input("Nhập lựa chọn của bạn: ").strip()

    if choice == "1":
        if len(product_list) == 0:
            # output: danh sách trống
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            # output: hiển thị danh sách sản phẩm
            print("\nDanh sách sản phẩm hiện tại:")

            for index, product in enumerate(product_list, start=1):
                # output: thông tin sản phẩm thứ i
                print(
                    f"{index}. Mã SP: {product['product_id']} | "
                    f"Tên: {product['product_name']} | "
                    f"Giá: {product['price']} | "
                    f"Số lượng: {product['quantity']}"
                )
    elif choice == "2":
        # input: mã sản phẩm mới
        product_id = input("Nhập mã sản phẩm: ").strip().upper()
        # input: tên sản phẩm mới
        product_name = input("Nhập tên sản phẩm: ").strip()

        duplicate = False

        for product in product_list:
            if product["product_id"] == product_id:
                duplicate = True
                break

        if duplicate:
            # output: thông báo trùng mã sản phẩm
            print("Mã sản phẩm bị trùng")
        else:
            # input: giá sản phẩm mới
            price_input = input("Nhập giá sản phẩm: ").strip()
            # input: số lượng sản phẩm mới
            quantity_input = input("Nhập số lượng sản phẩm: ").strip()

            if (not price_input.isdigit() or not quantity_input.isdigit() or int(price_input) <= 0 or int(quantity_input) <= 0):
                # output: giá hoặc số lượng không hợp lệ
                print("Giá/Số lượng không hợp lệ")
            else:
                new_product = {
                    "product_id": product_id,
                    "product_name": product_name,
                    "price": int(price_input),
                    "quantity": int(quantity_input)
                }

                product_list.append(new_product)

                # output: thêm sản phẩm thành công
                print("Thêm sản phẩm thành công")

    elif choice == "3":
        # input: mã sản phẩm cần cập nhật
        update_id = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()

        found = False

        for product in product_list:
            if product["product_id"] == update_id:
                found = True

                # input: tên sản phẩm mới
                new_name = input("Nhập tên sản phẩm mới: ").strip()
                # input: giá sản phẩm mới
                new_price = input("Nhập giá sản phẩm mới: ").strip()
                # input: số lượng mới
                new_quantity = input("Nhập số lượng mới: ").strip()

                if (not new_price.isdigit() or not new_quantity.isdigit() or int(new_price) <= 0 or int(new_quantity) <= 0):
                    # output: giá hoặc số lượng không hợp lệ
                    print("Giá/Số lượng không hợp lệ")
                else:
                    product["product_name"] = new_name
                    product["price"] = int(new_price)
                    product["quantity"] = int(new_quantity)

                    # output: cập nhật sản phẩm thành công
                    print("Cập nhật sản phẩm thành công")

                break

        if not found:
            # output: không tìm thấy sản phẩm cần cập nhật
            print("Không tìm thấy mã sản phẩm cần cập nhật!")

    elif choice == "4":
        # input: mã sản phẩm cần xóa
        delete_id = input("Nhập mã sản phẩm cần xóa: ").strip().upper()

        found = False

        for product in product_list:
            if product["product_id"] == delete_id:
                product_list.remove(product)
                found = True

                # output: xóa sản phẩm thành công
                print("Xóa sản phẩm thành công")
                break

        if not found:
            # output: không tìm thấy sản phẩm cần xóa
            print("Không tìm thấy mã sản phẩm cần xoá!")

    elif choice == "5":
        # output: thoát chương trình
        print("Thoát chương trình.")
        break

    else:
        # output: lựa chọn không hợp lệ
        print('Lựa chọn không hợp lệ, vui lòng nhập lại!')