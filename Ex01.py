# Input:
# account
# title
# desc
# hashtags
# choice

# Output:
# Báo cáo thống kê
# Tài khoản chuẩn hóa
# Kết quả kiểm tra hashtag hợp lệ
# Mô tả sau khi thay thế từ khóa
# Thông báo thoát chương trình
# Thông báo lỗi cho các edge cases

choice = "0"
account = ""
title = ""
desc = ""
hashtags = ""

while choice != "5":
    print("""
===== HỆ THỐNG QUẢN LÝ NỘI DUNG TIKTOK =====
1. Nhập và phân tích thông tin video
2. Chuẩn hóa tên tk
3. Kiểm tra tính hợp lệ của hashtag
4. Tìm kiếm và thay thế từ khoá trong mô tả
5. Thoát
============================================
""")
    choice = input("Nhập lựa chọn của bạn: ")

    match choice:
        case "1":
            account = input("Vui lòng nhập tên tk: ").strip()
            if account == "":
                print("Tên tài khoản không được rỗng")
                continue

            title = input("Nhập tiêu đề video: ").strip().title()
            desc = input("Nhập mô tả video: ").strip()
            if desc == "":
                print("Mô tả video không được rỗng")
                continue

            hashtags = input("Nhập hashtag (cách dấu ,): ").strip()

            count = 0
            print("Danh sách hashtag:")
            for tag in hashtags.split(","):
                tag = tag.strip()
                if tag != "":
                    print("-", tag)
                    count += 1

            print("Hệ thống hiển thị:")
            print("Tên tk:", account)
            print("Tiêu đề video:", title)
            print("Mô tả:", desc)
            print("Độ dài mô tả:", len(desc))
            print("Số lượng từ mô tả:", len(desc.split()))
            print("Số lượng hashtag:", count)
            print("Mô tả video (chữ thường):", desc.lower())
            print("Mô tả video (chữ hoa):", desc.upper())

        case "2":
            if account == "":
                print("Bạn chưa nhập tài khoản. Vui lòng chọn chức năng 1 trước.")
                continue
            standard_account = "@" + account.strip().lower()
            print("Tài khoản ban đầu:", account)
            print("Tài khoản chuẩn hóa:", standard_account)

        case "3":
            tag = input("Nhập 1 hashtag: ").strip()
            if tag == "":
                print("Hashtag không được rỗng")
                continue
            if tag[0] != "#":
                print("Hashtag phải bắt đầu bằng ký tự #")
                continue
            if " " in tag:
                print("Hashtag không được chứa khoảng trắng")
                continue
            if len(tag) < 2:
                print("Hashtag phải có ít nhất 2 ký tự, bao gồm cả ký tự #")
                continue

            valid = True
            for ch in tag[1:]:
                if not (ch.isalnum() or ch == "_"):
                    valid = False
                    break

            if not valid:
                print("Hashtag chỉ được chứa chữ cái, chữ số hoặc dấu gạch dưới sau ký tự #")
                continue

            print("Hashtag hợp lệ")

        case "4":
            if desc == "":
                print("Bạn chưa nhập mô tả. Vui lòng chọn chức năng 1 trước.")
                continue
            key_find = input("Nhập từ khoá cần tìm: ").strip()
            key_replace = input("Nhập từ khoá cần thay thế: ").strip()
            if desc.find(key_find) == -1:
                print("Không tìm thấy từ khoá")
            else:
                new_desc = desc.replace(key_find, key_replace)
                print("Mô tả sau khi thay thế:", new_desc)
                print("Số lần từ khoá xuất hiện:", desc.count(key_find))

        case "5":
            print("Thoát chương trình")
            break

        case _:
            print("Lựa chọn không hợp lệ. Vui lòng nhập từ 1 đến 5.")

