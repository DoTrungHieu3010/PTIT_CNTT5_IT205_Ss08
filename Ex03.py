# Input:
# sender_name, receiver_name
# sender_phone, receiver_phone
# pickup_address, delivery_address
# order_code
# note
# choice

# Output:
# Báo cáo thống kê 
# Mã đơn hàng chuẩn hóa
# Số điện thoại đã ẩn
# Ghi chú sau khi thay thế từ khóa
# Thông báo thoát chương trình
# Thông báo lỗi cho các edge cases

choice = "0"
sender_name = ""
receiver_name = ""
sender_phone = ""
receiver_phone = ""
pickup_address = ""
delivery_address = ""
order_code = ""
note = ""

while choice != "5":
    print("""
+===========================================================+
|   HỆ THỐNG QUẢN LÝ NỘI DUNG ĐƠN HÀNG GRAB EXPRESS         |
+===========================================================+
| 1. Nhập dữ liệu đơn hàng và xem báo cáo thống kê          |
| 2. Chuẩn hóa mã đơn hàng                                  |
| 3. Ẩn số điện thoại khách hàng                            |
| 4. Tìm kiếm và thay thế từ khóa trong ghi chú đơn hàng     |
| 5. Thoát chương trình                                     |
+===========================================================+
""")
    choice = input("Mời bạn chọn chức năng: ").strip()

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ")
        continue

    if int(choice) < 1 or int(choice) > 5:
        print("Lựa chọn không hợp lệ")
        continue

    match choice:
        case "1":
            sender_name = input("Tên người gửi: ").strip().title()
            if sender_name == "":
                print("Tên người gửi không được bỏ trống")
                continue

            sender_phone = input("SĐT người gửi: ").strip()
            if sender_phone == "":
                print("SĐT người gửi không được bỏ trống")
                continue

            pickup_address = input("Địa chỉ lấy hàng: ").strip()
            if pickup_address == "":
                print("Địa chỉ lấy hàng không được bỏ trống")
                continue

            receiver_name = input("Tên người nhận: ").strip().title()
            if receiver_name == "":
                print("Tên người nhận không được bỏ trống")
                continue

            receiver_phone = input("SĐT người nhận: ").strip()
            if receiver_phone == "":
                print("SĐT người nhận không được bỏ trống")
                continue

            delivery_address = input("Địa chỉ giao hàng: ").strip()
            if delivery_address == "":
                print("Địa chỉ giao hàng không được bỏ trống")
                continue

            note = input("Ghi chú giao hàng: ").strip()
            if note == "":
                print("Ghi chú giao hàng không được rỗng")
                continue

            print("=== Báo cáo thống kê ===")
            print("Tên người gửi:", sender_name)
            print("Tên người nhận:", receiver_name)
            print("Địa chỉ lấy hàng:", pickup_address)
            print("Địa chỉ giao hàng:", delivery_address)
            print("Ghi chú:", note)
            print("Độ dài ghi chú:", len(note))
            print("Số lượng từ trong ghi chú:", len(note.split()))
            print("Ghi chú (chữ thường):", note.lower())
            print("Ghi chú (chữ hoa):", note.upper())

        case "2":
            order_code = input("Nhập mã đơn hàng: ").strip().upper().replace(" ", "-")
            if not order_code.startswith("GRAB-"):
                order_code = "GRAB-" + order_code
            print("Mã đơn hàng chuẩn hóa:", order_code)

        case "3":
            for phone, label in [(sender_phone, "SĐT người gửi"), (receiver_phone, "SĐT người nhận")]:
                if phone == "":
                    print(label, "không được bỏ trống")
                    continue
                if not phone.isdigit():
                    print("Số điện thoại không hợp lệ:", phone)
                    continue
                if len(phone) != 10:
                    print("Số điện thoại không hợp lệ: Số điện thoại phải có đúng 10 ký tự")
                    continue
                hidden = phone[:3] + "*" * 5 + phone[-2:]
                print(label + ":", hidden)

        case "4":
            if note == "":
                print("Chưa có ghi chú giao hàng để tìm kiếm")
                continue
            key_find = input("Nhập từ khoá cần tìm: ").strip()
            key_replace = input("Nhập từ khoá cần thay thế: ").strip()
            if note.find(key_find) == -1:
                print("Không tìm thấy từ khoá")
            else:
                new_note = note.replace(key_find, key_replace)
                print("Số lần xuất hiện của từ khoá:", note.count(key_find))
                print("Ghi chú sau khi thay thế:", new_note)

        case "5":
            print("Thoát chương trình")
            break
