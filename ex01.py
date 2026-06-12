'''
Phân tích lỗi:
    - ZeroDivisionError là lỗi khi chương trình cố chia cho 0. 
    - Nếu tạm xóa ShowMaker khỏi danh sách, thì khi xử lý đến Chovy, 
    màn hình Console sẽ in ra thông báo ValueError. Vì trong Deaths của dict
    Chovy đang là kiểu str trong khi phải là int -> dữ liệu không hợp lệ
    - Cách đặt tên biến ds, x, n, k, d, a vi phạm nghiêm trọng chuẩn Clean Code. 
    Người đọc code buộc phải nhìn ngược lên phần giải thích hoặc suy đoán ngữ cảnh
    để hiểu biến đó đại diện cho cái gì -> không có tính "Self-documenting" (tự giải thích).
    Đổi thành:
        ds -> player_data_list
        x -> player_record
        n -> player_name
        k -> kills
        d -> deaths
        a -> assists
    Lợi ích của việc tách hàm calculate_kda theo nguyên tắc DRY:
        - Tái sử dụng (Reusability): Bạn có thể dùng lại hàm này ở bất kỳ đâu trong hệ thống (ví dụ: làm màn hình 
        thông tin chi tiết tuyển thủ, tính KDA tổng cả mùa giải) mà không cần viết lại công thức.
        - Dễ bảo trì và kiểm thử (Maintainability & Testing): Nếu ban tổ chức thay đổi công thức tính KDA (
        ví dụ: nhân thêm hệ số cho giải đấu quốc tế), bạn chỉ cần sửa đúng 1 vị trí trong hàm calculate_kda thay 
        vì đi tìm tất cả các file có công thức cũ để sửa. Bạn cũng có thể viết Unit Test cho riêng hàm này một cách dễ dàng.
        - Tách biệt trách nhiệm (Separation of Concerns): Hàm xử lý chính chỉ làm nhiệm vụ duyệt danh sách và hiển thị, 
        còn việc tính toán logic toán học được giao cho hàm chuyên biệt.
'''

# Sửa code
# Dữ liệu thống kê giải đấu Rikkei Esports (Tên tuyển thủ, Kills, Deaths, Assists)
player_data_list = [
    ("Faker", "10", "2", "8"),      # Tuyển thủ 1: Dữ liệu bình thường
    ("ShowMaker", "15", "0", "10"), # Tuyển thủ 2: Không chết mạng nào (Deaths = 0)
    ("Chovy", "12", "ba", "5")      # Tuyển thủ 3: Lỗi API trả về chữ 'ba' thay vì số 3
]

def calculate_kda(kills_str, deaths_str, assists_str):
    """
    Hàm chuyên biệt để ép kiểu dữ liệu và tính toán chỉ số KDA.
    Kích hoạt ngoại lệ ValueError nếu ép kiểu sai, hoặc ZeroDivisionError nếu deaths = 0.
    """
    kills = int(kills_str)
    deaths = int(deaths_str)
    assists = int(assists_str)
    
    # Thực hiện phép tính KDA theo công thức chuẩn
    return (kills + assists) / deaths


def display_kda_leaderboard(player_data_list):
    """
    Hàm duyệt danh sách hồ sơ tuyển thủ, điều phối tính toán và xử lý ngoại lệ
    để đảm bảo hệ thống không bị crash giữa chừng.
    """
    print("--- BẢNG XẾP HẠNG KDA ---")
    
    for player_record in player_data_list:
        # Giải nén tuple dữ liệu với tên biến rõ nghĩa (Clean Code)
        player_name, kills, deaths, assists = player_record
        
        try:
            # Gọi hàm tính toán tách biệt (Modular)
            kda_score = calculate_kda(kills, deaths, assists)
            print(f"Tuyển thủ {player_name} có chỉ số KDA là: {kda_score:.1f}")
            
        except ZeroDivisionError:
            # Bẫy lỗi chia cho 0 khi tuyển thủ không chết mạng nào
            print(f"Tuyển thủ {player_name}: KDA Hoàn hảo (Perfect Game)!")
            
        except ValueError:
            # Bẫy lỗi khi dữ liệu API truyền vào không phải là số hợp lệ
            print(f"Tuyển thủ {player_name}: Lỗi dữ liệu không hợp lệ!")
            
        # Hệ thống tự động chuyển sang vòng lặp tiếp theo nhờ cơ chế try-except 
        # mà không cần từ khóa 'continue' dư thừa (đoạn code sạch hơn).

    print("--- HOÀN TẤT ---")

# Chạy hệ thống vận hành giải đấu
display_kda_leaderboard(player_data_list)