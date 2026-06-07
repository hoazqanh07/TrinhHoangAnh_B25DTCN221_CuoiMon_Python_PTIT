players = []


def get_title(score):
    if score > 40:
        return "Vàng"
    elif score > 20:
        return "Bạc"
    return "Đồng"


def calculate_score(goals, assists):
    return goals * 2 + assists


def show_players():
    if len(players) == 0:
        print("Danh sách trống")
        return

    print(f"{'Mã':<10}{'Tên':<20}{'Trận':<10}{'BT':<10}{'KT':<10}{'Điểm':<10}{'Danh hiệu'}")

    for player in players:
        print(
            f"{player['ma_ct']:<10}"
            f"{player['ten_ct']:<20}"
            f"{player['so_tran']:<10}"
            f"{player['ban_thang']:<10}"
            f"{player['kien_tao']:<10}"
            f"{player['diem_thanh_tich']:<10}"
            f"{player['danh_hieu']}"
        )


def add_player():
    ma_ct = input("Nhập mã cầu thủ: ").strip().upper()

    for player in players:
        if player["ma_ct"] == ma_ct:
            print("Mã cầu thủ đã tồn tại")
            return

    ten_ct = input("Nhập tên cầu thủ: ")

    try:
        so_tran = int(input("Nhập số trận: "))
        ban_thang = int(input("Nhập bàn thắng: "))
        kien_tao = int(input("Nhập kiến tạo: "))

        if so_tran < 0 or ban_thang < 0 or kien_tao < 0:
            print("Dữ liệu phải >= 0")
            return

    except ValueError:
        print("Dữ liệu không hợp lệ")
        return

    diem = calculate_score(ban_thang, kien_tao)

    players.append({
        "ma_ct": ma_ct,
        "ten_ct": ten_ct,
        "so_tran": so_tran,
        "ban_thang": ban_thang,
        "kien_tao": kien_tao,
        "diem_thanh_tich": diem,
        "danh_hieu": get_title(diem)
    })

    print("Thêm thành công")


def update_player():
    ma_ct = input("Nhập mã cầu thủ: ").strip().upper()

    for player in players:
        if player["ma_ct"] == ma_ct:

            try:
                player["ban_thang"] = int(input("Bàn thắng mới: "))
                player["kien_tao"] = int(input("Kiến tạo mới: "))

                if player["ban_thang"] < 0 or player["kien_tao"] < 0:
                    print("Dữ liệu phải >= 0")
                    return

            except ValueError:
                print("Dữ liệu không hợp lệ")
                return

            diem = calculate_score(
                player["ban_thang"],
                player["kien_tao"]
            )

            player["diem_thanh_tich"] = diem
            player["danh_hieu"] = get_title(diem)

            print("Cập nhật thành công")
            return

    print("Không tìm thấy cầu thủ")


def delete_player():
    ma_ct = input("Nhập mã cầu thủ: ").strip().upper()

    for i in range(len(players)):
        if players[i]["ma_ct"] == ma_ct:

            confirm = input("Bạn có chắc muốn xóa? (Y/N): ").upper()

            if confirm == "Y":
                players.pop(i)
                print("Xóa thành công")
            else:
                print("Đã hủy")

            return

    print("Không tìm thấy cầu thủ")


def search_player():
    keyword = input("Nhập mã hoặc tên cầu thủ: ").lower()

    found = False

    for player in players:
        if keyword in player["ma_ct"].lower() or keyword in player["ten_ct"].lower():
            print(player)
            found = True

    if not found:
        print("Không tìm thấy")


def sort_players():
    print("""
1. Điểm thành tích giảm dần
2. Bàn thắng giảm dần
""")

    choice = input("Lựa chọn: ")

    if choice == "1":
        players.sort(
            key=lambda x: x["diem_thanh_tich"],
            reverse=True
        )
    elif choice == "2":
        players.sort(
            key=lambda x: x["ban_thang"],
            reverse=True
        )
    else:
        print("Lựa chọn không hợp lệ")
        return

    print("Sắp xếp thành công")


def statistics_title():
    vang = 0
    bac = 0
    dong = 0

    for player in players:
        if player["danh_hieu"] == "Vàng":
            vang += 1
        elif player["danh_hieu"] == "Bạc":
            bac += 1
        else:
            dong += 1

    print("Vàng:", vang)
    print("Bạc:", bac)
    print("Đồng:", dong)


def count_by_title():
    statistics_title()


def max_min_title():
    if len(players) == 0:
        print("Danh sách trống")
        return

    max_score = max(player["diem_thanh_tich"] for player in players)
    min_score = min(player["diem_thanh_tich"] for player in players)

    print("\n=== Thành tích cao nhất ===")
    for player in players:
        if player["diem_thanh_tich"] == max_score:
            print(player)

    print("\n=== Thành tích thấp nhất ===")
    for player in players:
        if player["diem_thanh_tich"] == min_score:
            print(player)


while True:
    print("""
        =========== QUẢN LÝ CẦU THỦ ===========
        1. Hiển thị danh sách cầu thủ
        2. Thêm mới cầu thủ
        3. Cập nhật thông tin cầu thủ
        4. Xóa cầu thủ
        5. Tìm kiếm cầu thủ
        6. Sắp xếp danh sách cầu thủ
        7. Thống kê cầu thủ theo danh hiệu
        8. Thống kê số lượng cầu thủ theo danh hiệu
        9. Hiển thị cầu thủ có thành tích cao nhất/thấp nhất
        10. Thoát
        =======================================
""")

    choice = input("Nhập lựa chọn: ")

    match choice:
        case "1":
            show_players()
        case "2":
            add_player()
        case "3":
            update_player()
        case "4":
            delete_player()
        case "5":
            search_player()
        case "6":
            sort_players()
        case "7":
            statistics_title()
        case "8":
            count_by_title()
        case "9":
            max_min_title()
        case "10":
            print("Thoát chương trình")
            break
        case _:
            print("Lựa chọn không hợp lệ")