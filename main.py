'''
PHÂN TÍCH & THIẾT KẾ HỆ THỐNG

1. MỤC TIÊU HỆ THỐNG
- Nhập và chuẩn hóa tên đội tuyển.
- Tạo lịch thi đấu vòng tròn một lượt.
- Sinh mã trận đấu tự động.
- Tối ưu tạo cặp đấu bằng itertools.combinations().
- Áp dụng:
    + split()
    + List Comprehension
    + String slicing
    + F-String formatting

2. PHÂN TÍCH combinations() VÀ permutations()

- itertools.combinations():
    + Sinh tổ hợp.
    + Không quan tâm thứ tự.

Ví dụ:
    combinations(["A", "B"], 2)

Kết quả:
    (A, B)

- itertools.permutations():
    + Sinh chỉnh hợp.
    + Có xét thứ tự.

Ví dụ:
    permutations(["A", "B"], 2)

Kết quả:
    (A, B)
    (B, A)

3. TẠI SAO PHẢI DÙNG combinations()

- Giải đấu vòng tròn một lượt:
    + Mỗi đội chỉ gặp nhau đúng 1 lần.

- Nếu dùng permutations():
    A vs B
    B vs A

=> Trùng trận đấu.

- combinations() giúp:
    + Không trùng lặp
    + Không cần nested loop
    + Tối ưu code

4. LUỒNG XỬ LÝ CHỨC NĂNG 1
- Người dùng nhập tên đội.
- split(",") để tách danh sách.
- strip() để xóa khoảng trắng dư.
- upper() để chuẩn hóa viết hoa.
- Dùng List Comprehension xử lý nhanh.
- Loại bỏ đội trùng tên.

5. LUỒNG XỬ LÝ CHỨC NĂNG 2
- Kiểm tra tối thiểu 2 đội.
- Dùng:
    itertools.combinations(teams_list, 2)

- Sinh các cặp đấu:
    TEAM A vs TEAM B

- Lưu vào match_schedule.

6. LUỒNG XỬ LÝ CHỨC NĂNG 3
- split(" vs ") để tách 2 đội.
- Lấy 3 ký tự đầu:
    team[0:3]

- Nếu tên ngắn hơn 3 ký tự:
    dùng padding:
        {:X<3}

Ví dụ:
    T1 -> T1X

7. PHÂN TÍCH SINH MATCH ID

Ví dụ:
    M01-T1X-GEN

- M01:
    + 01 được format bằng:
        {:02d}

- Ý nghĩa:
    + 2 chữ số
    + tự thêm số 0 phía trước

Ví dụ:
    1 -> 01
    5 -> 05
    12 -> 12

8. EDGE CASES

- Ít hơn 2 đội:
    "Lỗi: Cần tối thiểu 2 đội để tạo lịch thi đấu."

- Chưa tạo lịch thi đấu:
    "Vui lòng tạo lịch thi đấu trước khi sinh mã ID."

- Đội trùng tên:
    + Loại bỏ trước khi lưu.

9. THIẾT KẾ HÀM
- Mỗi hàm xử lý 1 nhiệm vụ riêng.
- Dễ tái sử dụng.
- Dễ kiểm thử.
- Dễ bảo trì.

10. KỸ THUẬT ĐÃ SỬ DỤNG
- itertools.combinations()
- split()
- append()
- List Comprehension
- F-String formatting
- String slicing
- match-case
- Docstring
- snake_case
'''

# Hệ Thống Bốc Thăm & Ghép Đội Giải Đấu (Esports Matchmaker)

# GLOBAL VARIABLES
teams_list = []
match_schedule = []


# TEAM FUNCTIONS
def split_teams(text: str):
    """
    Tách danh sách đội
    """
    return text.split(",")


def clean_team_name(team: str):
    """
    Chuẩn hóa tên đội
    """
    return team.strip().upper()


def remove_duplicate_teams(teams: list):
    """
    Loại bỏ đội trùng tên
    """
    unique_teams = []

    for team in teams:
        if team not in unique_teams:
            unique_teams.append(team)

    return unique_teams


def input_teams(text: str):
    """
    Nhập danh sách đội
    """
    global teams_list

    teams = split_teams(text)

    cleaned_teams = [
        clean_team_name(team)
        for team in teams
        if clean_team_name(team)
    ]

    teams_list = remove_duplicate_teams(cleaned_teams)

    return teams_list


# MATCH FUNCTIONS
def create_match_text(team_a: str, team_b: str):
    """
    Tạo chuỗi trận đấu
    """
    return f"{team_a} vs {team_b}"


def generate_matches():
    """
    Tạo lịch thi đấu
    """
    global match_schedule

    if len(teams_list) < 2:
        print("Lỗi: Cần tối thiểu 2 đội để tạo lịch thi đấu.")
        return []

    match_schedule = []

    for i in range(len(teams_list)):

        for j in range(i + 1, len(teams_list)):

            team_a = teams_list[i]
            team_b = teams_list[j]

            match_text = create_match_text(
                team_a,
                team_b
            )

            match_schedule.append(match_text)

    return match_schedule


def print_matches():
    """
    In lịch thi đấu
    """
    print("\n--- LỊCH THI ĐẤU VÒNG BẢNG ---")

    matches = generate_matches()

    if matches:
        for index, match in enumerate(matches, 1):
            print(f"{index}. {match}")

        print(f"Tổng số trận đấu: {len(matches)} trận.")


# MATCH ID FUNCTIONS
def split_match(match: str):
    """
    Tách tên 2 đội
    """
    return match.split(" vs ")


def short_team_name(team: str):
    """
    Lấy 3 ký tự đầu và padding X
    """
    return f"{team[0:3]:X<3}"


def create_match_id(index: int, team_a: str, team_b: str):
    """
    Tạo mã trận đấu
    """
    short_a = short_team_name(team_a)
    short_b = short_team_name(team_b)

    return f"M{index:02d}-{short_a}-{short_b}"


def generate_match_ids():
    """
    Sinh mã trận đấu
    """
    if not match_schedule:
        print("Vui lòng tạo lịch thi đấu trước khi sinh mã ID.")
        return []

    result = []

    for index, match in enumerate(match_schedule, 1):

        team_a, team_b = split_match(match)

        match_id = create_match_id(
            index,
            team_a,
            team_b
        )

        result.append((match, match_id))

    return result


def print_match_ids():
    """
    In mã trận đấu
    """
    print("\n--- MÃ TRẬN ĐẤU (MATCH ID) ---")

    data = generate_match_ids()

    if data:
        for index, (match, match_id) in enumerate(data, 1):

            print(
                f"Trận {index} ({match}) "
                f"-> ID: {match_id}"
            )


# MENU
while True:
    print("\n============= ESPORTS MATCHMAKER =============")
    print("1. Nhập danh sách Đội tuyển")
    print("2. Tạo lịch thi đấu")
    print("3. Tạo mã trận đấu tự động")
    print("4. Đóng hệ thống")
    print("==============================================")

    choice = input("Chọn chức năng (1-4): ")

    match choice:

        case "1":
            print("\n--- NHẬP DANH SÁCH ---")

            data = input(
                "Nhập các đội "
                "(cách nhau bởi dấu phẩy): "
            )

            teams = input_teams(data)

            print(
                f"Đã ghi nhận {len(teams)} đội: "
                f"{teams}"
            )

        case "2":
            print_matches()

        case "3":
            print_match_ids()

        case "4":
            print("Hệ thống đã đóng.")
            break

        case _:
            print("Lựa chọn không hợp lệ!")