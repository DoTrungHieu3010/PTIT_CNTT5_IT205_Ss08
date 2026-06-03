# Input:
# shop_name
# product_name
# desc
# category
# keywords
# discount_code
# choice

# Output:
# Báo cáo thống kê
# Tên shop chuẩn hóa
# Kết quả kiểm tra mã giảm giá hợp lệ
# Mô tả sau khi thay thế từ khóa
# Thông báo thoát chương trình
# Thông báo lỗi cho các edge cases

choice = "0"
shop_name = ""
product_name = ""
desc = ""
category = ""
keywords = []
discount_code = ""

while choice != "5":
    print("""
+==============================================================+
|   HỆ THỐNG QUẢN LÝ NỘI DUNG SẢN PHẨM SHOPEE                  |
+==============================================================+
| 1. Nhập dữ liệu sản phẩm và xem báo cáo thống kê             |
| 2. Chuẩn hóa tên shop                                        |
| 3. Kiểm tra mã giảm giá hợp lệ                               |
| 4. Tìm kiếm và thay thế từ khóa trong mô tả sản phẩm         |
| 5. Thoát chương trình                                        |
+==============================================================+
""")
    choice = input("Mời bạn chọn chức năng: ").strip()

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ. Vui lòng nhập số từ 1 đến 5.")
        continue

    if int(choice) < 1 or int(choice) > 5:
        print("Lựa chọn không hợp lệ. Vui lòng nhập số từ 1 đến 5.")
        continue

    match choice:
        case "1":
            shop_name = input("Nhập tên shop: ").strip()
            if shop_name == "":
                print("Tên shop không được bỏ trống")
                continue

            product_name = input("Nhập tên sản phẩm: ").strip().title()
            desc = input("Nhập mô tả sản phẩm: ").strip()
            if desc == "":
                print("Mô tả sản phẩm không được rỗng")
                continue

            category = input("Nhập danh mục sản phẩm: ").strip().lower()
            keywords_input = input("Nhập danh sách từ khóa : ")
            keywords = []
            for kw in keywords_input.split(","):
                kw = kw.strip()
                if kw != "":
                    keywords.append(kw)

            print("=== Báo cáo thống kê ===")
            print("Tên shop:", shop_name)
            print("Tên sản phẩm:", product_name)
            print("Mô tả:", desc)
            print("Độ dài mô tả:", len(desc))
            print("Danh mục sản phẩm:", category)
            print("Danh sách từ khóa:", keywords)
            print("Số lượng từ khóa:", len(keywords))
            print("Mô tả (chữ thường):", desc.lower())
            print("Mô tả (chữ hoa):", desc.upper())

        case "2":
            if shop_name == "":
                print("Bạn chưa nhập tên shop. Vui lòng chọn chức năng 1 trước.")
                continue
            normalized_shop = shop_name.strip().lower().replace(" ", "-")
            if not normalized_shop.startswith("shop-"):
                normalized_shop = "shop-" + normalized_shop
            print("Tên shop ban đầu:", shop_name)
            print("Tên shop chuẩn hóa:", normalized_shop)

        case "3":
            discount_code = input("Nhập mã giảm giá: ").strip()
            if discount_code == "":
                print("Mã giảm giá không được rỗng")
                continue
            if " " in discount_code:
                print("Mã giảm giá không được chứa khoảng trắng")
                continue
            if len(discount_code) < 6 or len(discount_code) > 12:
                print("Mã giảm giá phải có độ dài từ 6 đến 12 ký tự")
                continue
            if discount_code != discount_code.upper():
                print("Mã giảm giá phải được viết hoa toàn bộ")
                continue
            if not discount_code.isalnum():
                print("Mã giảm giá chỉ được chứa chữ cái và chữ số")
                continue
            if not discount_code.startswith("SALE"):
                print("Mã giảm giá phải bắt đầu bằng chuỗi SALE")
                continue
            print("Mã giảm giá hợp lệ")

        case "4":
            if desc == "":
                print("Bạn chưa nhập mô tả sản phẩm. Vui lòng chọn chức năng 1 trước.")
                continue
            key_find = input("Nhập từ khoá cần tìm: ").strip()
            key_replace = input("Nhập từ khoá cần thay thế: ").strip()
            if desc.find(key_find) == -1:
                print("Không tìm thấy từ khoá")
            else:
                new_desc = desc.replace(key_find, key_replace)
                print("Số lần xuất hiện của từ khoá:", desc.count(key_find))
                print("Mô tả sau khi thay thế:", new_desc)

        case "5":
            print("Thoát chương trình")
            break
