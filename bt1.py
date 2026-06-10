def calculate_kda(kills, deaths, assists):
    """Tính chỉ số KDA, ném ra ngoại lệ nếu dữ liệu không hợp lệ."""
    return (int(kills) + int(assists)) / int(deaths)

def process_kda_data(players_data):
    print("--- BẢNG XẾP HẠNG KDA ---")
    
    for player in players_data:
        name, kills, deaths, assists = player
        
        try:
            kda = calculate_kda(kills, deaths, assists)
            print(f"Tuyển thủ {name} có chỉ số KDA là: {kda}")
            
        except ZeroDivisionError:
            print(f"Tuyển thủ {name}: KDA Hoàn hảo (Perfect Game)!")
            
        except ValueError:
            print(f"Tuyển thủ {name}: Lỗi dữ liệu không hợp lệ!")
            
    print("--- HOÀN TẤT ---")

data = [
    ("Faker", "10", "2", "8"),
    ("ShowMaker", "15", "0", "10"),
    ("Chovy", "12", "ba", "5")
]

process_kda_data(data)