# ================================================================
# Module: Tính KDA cho Rikkei Esports Tournament System
# Tác giả: Software Engineer @ Rikkei Esports
# ================================================================

# Dữ liệu thống kê: (Tên tuyển thủ, Kills, Deaths, Assists)
player_stats_list = [
    ("Faker",     "10", "2",   "8"),   # Dữ liệu bình thường
    ("ShowMaker", "15", "0",   "10"),  # Deaths = 0 → KDA hoàn hảo
    ("Chovy",     "12", "ba",  "5")    # Lỗi API: dữ liệu không hợp lệ
]


def calculate_kda(kills: int, deaths: int, assists: int) -> float:
    """
    Tính chỉ số KDA theo công thức chuẩn: (Kills + Assists) / Deaths.
    Raises:
        ZeroDivisionError: Nếu deaths = 0 (Perfect Game).
    """
    return (kills + assists) / deaths


def display_kda_rankings(player_stats_list: list) -> None:
    """
    Duyệt danh sách tuyển thủ, tính và hiển thị KDA từng người.
    Xử lý các trường hợp lỗi mà không làm sập chương trình.
    """
    print("--- BẢNG XẾP HẠNG KDA ---")

    for player_record in player_stats_list:
        player_name = player_record[0]
        kills_str   = player_record[1]
        deaths_str  = player_record[2]
        assists_str = player_record[3]

        try:
            # Ép kiểu dữ liệu từ chuỗi sang số nguyên
            kills   = int(kills_str)
            deaths  = int(deaths_str)
            assists = int(assists_str)

            # Gọi hàm tính KDA tách biệt
            kda = calculate_kda(kills, deaths, assists)
            print(f"Tuyển thủ {player_name} có chỉ số KDA là: {kda:.2f}")

        except ZeroDivisionError:
            print(f"Tuyển thủ {player_name}: KDA Hoàn hảo (Perfect Game)!")
            continue

        except ValueError:
            print(f"Tuyển thủ {player_name}: Lỗi dữ liệu không hợp lệ!")
            continue


# ================================================================
# Chạy hệ thống
# ================================================================
display_kda_rankings(player_stats_list)