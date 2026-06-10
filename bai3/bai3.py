import logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("tournament_app.log"),
        logging.StreamHandler()
    ]
)


matches = [
    {
        "match_id": "M01",
        "team_a": "T1",
        "team_b": "GenG",
        "score_a": 2,
        "score_b": 1,
        "status": "Completed"
    },
    {
        "match_id": "M02",
        "team_a": "JDG",
        "team_b": "BLG",
        "score_a": 0,
        "score_b": 0,
        "status": "Pending"
    }
]
def determine_winner(match):
    """
    Xác định đội thắng trận đấu.

    Args:
        match (dict): Thông tin trận đấu

    Returns:
        str: tên đội thắng / Draw / Not Started
    """
    if match.get("status") == "Pending":
        return "Not Started"

    score_a = match.get("score_a", 0)
    score_b = match.get("score_b", 0)

    if score_a > score_b:
        return match["team_a"]
    elif score_b > score_a:
        return match["team_b"]
    else:
        return "Draw"



def display_matches(matches):
    print("\n--- LỊCH THI ĐẤU & KẾT QUẢ ---")
    if not matches:
        print("Hiện chưa có trận đấu nào trong hệ thống.")
        return

    print("Mã trận | Đội A | Đội B | Tỷ số | Trạng thái")
    print("-" * 60)

    for match in matches:
        score = f"{match.get('score_a', 0)}-{match.get('score_b', 0)}"
        print(f"{match['match_id']:7} | {match['team_a']:5} | {match['team_b']:5} | {score:5} | {match['status']}")
    logging.info("User viewed the match list.")



def input_score(team_name):
    while True:
        try:
            value = int(input(f"Nhập điểm {team_name}: "))
            if value < 0:
                raise ValueError("Negative score")
            return value
        except ValueError as e:
            logging.error(f"Invalid score input: {e}")
            print("Điểm số phải là số nguyên >= 0. Nhập lại.")


def add_match(matches):
    """Thêm trận đấu mới."""
    print("\n--- THÊM TRẬN ĐẤU MỚI ---")

    match_id = input("Nhập mã trận đấu: ").strip()
    team_a = input("Nhập tên Đội A: ").strip()
    team_b = input("Nhập tên Đội B: ").strip()

    if not match_id:
        print("Mã trận đấu không được để trống.")
        logging.warning("User tried to add a match with empty match ID.")
        return

    if not team_a or not team_b:
        print("Tên đội không được để trống.")
        logging.warning("User tried to add a match with empty team name.")
        return

    for match in matches:
        if match["match_id"] == match_id:
            print(f"Lỗi: Mã trận đấu {match_id} đã tồn tại.")
            logging.warning(f"Match ID {match_id} already exists.")
            return

    new_match = {
        "match_id": match_id,
        "team_a": team_a,
        "team_b": team_b,
        "score_a": 0,
        "score_b": 0,
        "status": "Pending"
    }

    matches.append(new_match)
    print(f"Thành công: Đã thêm trận đấu {match_id}.")
    logging.info(f"Match {match_id} added successfully")

def update_score(matches):
    """Cập nhật tỷ số trận đấu."""
    print("\n--- CẬP NHẬT TỶ SỐ ---")
    match_id = input("Nhập mã trận đấu: ").strip()

    for match in matches:
        if match["match_id"] == match_id:
                print(f"{match['team_a']} vs {match['team_b']} ({match['status']})")
                score_a = input_score(match["team_a"])
                score_b = input_score(match["team_b"])

                match["score_a"] = score_a
                match["score_b"] = score_b

                if score_a == 0 and score_b == 0:
                    confirm = input("0-0. Xác nhận hoàn thành? (y/n): ").lower()
                    if confirm != "y":
                        match["status"] = "Pending"
                    else:
                        match["status"] = "Completed"
                else:
                    match["status"] = "Completed"

                print("Cập nhật thành công!")
                logging.info(f"Match {match_id} score updated successfully")
                return
    print(f"Không tìm thấy trận đấu {match_id}.")
    logging.warning(f"User tried to update non-existing match {match_id}")


def generate_report(matches):
    """Báo cáo thống kê."""
    print("\n--- BÁO CÁO GIẢI ĐẤU ---")

    count = 0

    for match in matches:
        if match["status"] == "Completed":
            winner = determine_winner(match)
            print(f"{match['match_id']}: {match['team_a']} {match['score_a']}-{match['score_b']} {match['team_b']} | Winner: {winner}")
            count += 1

    if count == 0:
        print("Chưa có trận hoàn thành.")

    print(f"Tổng số trận hoàn thành: {count}")
    logging.info("User generated tournament report.")


def main():
    while True:
        choice = input("""===== HỆ THỐNG QUẢN LÝ GIẢI ĐẤU RIKKEI ESPORTS =====
1. Hiển thị lịch thi đấu & Kết quả
2. Thêm trận đấu mới
3. Cập nhật tỷ số trận đấu
4. Báo cáo thống kê
5. Thoát chương trình
================================================== 
Chọn chức năng (1-5):""").strip()
        match choice:
            case "1":
                display_matches(matches)
            case "2":
                add_match(matches)
            case "3":
                update_score(matches)
            case "4":
                generate_report(matches)
            case "5":
                logging.info("System shutdown by user")
                print("Thoát chương trình")
                break
            case _:
                print("Không có lựa chọn này")
                logging.warning("Invalid menu choice selected")
if __name__ == "__main__":
    main()
