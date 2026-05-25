du_lieu = "   nGuyen vaN aN  ;  2004   "

lua_chon = ""

while True:

    print(
        "\n===== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====\n"
        "1. Hiển thị chuỗi dữ liệu gốc\n"
        "2. Chuẩn hóa Họ tên và giới tính\n"
        "3. Tạo Mã ID và Email tự động\n"
        "4. Thoát chương trình\n"
        + "=" * 38
    )

    lua_chon = input("\nNhập lựa chọn của bạn : ")

    if lua_chon == "1":

        print("\n=== HIỂN THỊ DỮ LIỆU GỐC ===\n")
        print(du_lieu)

    elif lua_chon == "2":

        print("\n=== KẾT QUẢ CHUẨN HÓA DỮ LIỆU ===\n")

        tach = du_lieu.strip().split(";")

        ho_ten = tach[0].strip().title()
        tuoi = 2026 - int(tach[1].strip())

        print("Họ và tên :", ho_ten)
        print("Tuổi hiện tại :", tuoi)

    elif lua_chon == "3":

        print("\n" + "=" * 38)
        print("\n=== THẺ THÀNH VIÊN MỚI ===\n")
        print("=" * 38)

        tach = du_lieu.strip().split(";")

        ten_day_du = tach[0].strip().title()
        nam_sinh = int(tach[1].strip())
        tuoi = 2026 - nam_sinh

        ds_ten = ten_day_du.split()

        ho = ds_ten[0][0].lower()
        dem = ds_ten[1][0].lower()
        ten = ds_ten[-1]

        ma_id = ten.upper() + str(tuoi)
        email = ho + dem + ten.lower() + "@gmail.com"

        print("\nHọ và tên :", ten_day_du)
        print("Mã ID :", ma_id)
        print("Email :", email)

        print("\n" + "=" * 38)

    elif lua_chon == "4":

        print("\nChương trình đã kết thúc !")
        break

    else:

        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")