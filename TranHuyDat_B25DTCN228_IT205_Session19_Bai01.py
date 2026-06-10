# 1. LỖI ZeroDivisionError:
# - ShowMaker có deaths = 0
# - Công thức: (kills + assists) / deaths
# - => chia cho 0 => Python crash luôn chương trình
# 2. LỖI ValueError:
# - Chovy có deaths = "ba"
# - int("ba") không convert được => lỗi ValueError
# 3. CLEAN CODE:
# - ds, x, n, k, d, a quá tối nghĩa
# - nên đổi:
#   ds -> player_stats
#   x  -> player
#   n  -> name
#   k  -> kills
#   d  -> deaths
#   a  -> assists
# => giúp code tự đọc được (self-documenting)
# 4. VIỆC TÁCH HÀM calculate_kda:
# - tránh lặp lại công thức (DRY principle)
# - dễ test, dễ debug
# - sửa 1 chỗ áp dụng toàn hệ thống

data = [
    ("Faker", "10", "2", "8"),
    ("ShowMaker", "15", "0", "10"),
    ("Chovy", "12", "ba", "5"),
]


def calculate_kda(kills, deaths, assists):
    return (kills + assists) / deaths


def tinh_toan(player_stats):
    print("--- BẢNG XẾP HẠNG KDA ---")

    for player in player_stats:
        name, kills, deaths, assists = player

        try:
            kills = int(kills)
            deaths = int(deaths)
            assists = int(assists)

            kda = calculate_kda(kills, deaths, assists)
            print(f"{name}: KDA = {kda}")

        except ZeroDivisionError:
            print(f"{name}: KDA Hoàn hảo (Perfect Game)!")

        except ValueError:
            print(f"{name}: Lỗi dữ liệu không hợp lệ!")

        continue


tinh_toan(data)
