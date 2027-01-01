"""Quiz game: console menu. Run with: python main.py"""

import sys

import mysql.connector

from database import connect
from game import GameDoVui

QUESTIONS_PER_GAME = 10

MENU = """
========== GAME ĐỐ VUI ==========
1. Chơi game
2. Bảng xếp hạng
3. Lịch sử chơi
4. Danh sách câu hỏi
5. Thêm câu hỏi
6. Sửa câu hỏi
7. Xóa câu hỏi
0. Thoát"""


# ----- input helpers -----
def ask_text(prompt, default=None):
    """Ask until something is entered; Enter keeps the default if there is one."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        if default is not None:
            return default
        print("Không được để trống.")


def ask_answer(prompt, default=None):
    while True:
        value = ask_text(prompt, default).upper()
        if value in ("A", "B", "C", "D"):
            return value
        print("Vui lòng nhập A, B, C hoặc D.")


def ask_question_id(game, prompt):
    """Return the chosen question, or None if it does not exist."""
    value = input(prompt).strip()
    question = game.get_question(int(value)) if value.isdecimal() else None
    if question is None:
        print("Không tìm thấy câu hỏi.")
    return question


def print_question(question):
    print(question["noi_dung"])
    for letter in "ABCD":
        print(f"   {letter}. {question['lua_' + letter.lower()]}")


# ----- menu actions -----
def play(game):
    player = game.get_or_create_player(ask_text("Tên người chơi: "))
    questions = game.random_questions(QUESTIONS_PER_GAME)
    if not questions:
        print("Chưa có câu hỏi nào, hãy thêm câu hỏi trước (mục 5).")
        return

    print(f"Chào {player['ten']}! Bạn có {len(questions)} câu hỏi.")
    correct = 0
    for number, question in enumerate(questions, start=1):
        print(f"\nCâu {number}/{len(questions)}: ", end="")
        print_question(question)
        if ask_answer("Trả lời (A/B/C/D): ") == question["dap_an"]:
            correct += 1
            print("Chính xác!")
        else:
            print(f"Sai rồi! Đáp án đúng là {question['dap_an']}.")

    score = game.save_result(player["id_nc"], len(questions), correct)
    print(f"\nKẾT QUẢ: đúng {correct}/{len(questions)} câu, được {score} điểm.")


def show_leaderboard(game):
    rows = game.leaderboard()
    if not rows:
        print("Chưa có lượt chơi nào.")
        return
    print(f"{'Hạng':<6}{'Người chơi':<25}{'Điểm cao':>10}{'Số lượt':>10}")
    print("-" * 51)
    for rank, row in enumerate(rows, start=1):
        print(f"{rank:<6}{row['ten']:<25}{row['diem_cao']:>10}{row['so_luot']:>10}")


def show_history(game):
    rows = game.history(ask_text("Tên người chơi: "))
    if not rows:
        print("Người chơi này chưa có lượt chơi nào.")
    for row in rows:
        print(
            f"{row['ngay_choi']:%d/%m/%Y %H:%M} - đúng {row['so_dung']}/{row['so_cau']} câu"
            f" - {row['diem']} điểm"
        )


def show_questions(game):
    for question in game.list_questions():
        print(f"[{question['id_ch']}] ", end="")
        print_question(question)
        print(f"   Đáp án: {question['dap_an']}")


def add_question(game):
    id_ch = game.add_question(
        ask_text("Câu hỏi: "),
        ask_text("A: "),
        ask_text("B: "),
        ask_text("C: "),
        ask_text("D: "),
        ask_answer("Đáp án đúng (A/B/C/D): "),
    )
    print(f"Đã thêm câu hỏi, mã {id_ch}.")


def update_question(game):
    q = ask_question_id(game, "Mã câu hỏi cần sửa: ")
    if q is None:
        return
    print("Nhấn Enter để giữ nguyên giá trị cũ.")
    game.update_question(
        q["id_ch"],
        ask_text(f"Câu hỏi [{q['noi_dung']}]: ", q["noi_dung"]),
        ask_text(f"A [{q['lua_a']}]: ", q["lua_a"]),
        ask_text(f"B [{q['lua_b']}]: ", q["lua_b"]),
        ask_text(f"C [{q['lua_c']}]: ", q["lua_c"]),
        ask_text(f"D [{q['lua_d']}]: ", q["lua_d"]),
        ask_answer(f"Đáp án đúng [{q['dap_an']}]: ", q["dap_an"]),
    )
    print("Đã cập nhật câu hỏi.")


def delete_question(game):
    q = ask_question_id(game, "Mã câu hỏi cần xóa: ")
    if q and input(f"Xóa '{q['noi_dung']}'? (c/k): ").strip().lower() == "c":
        game.delete_question(q["id_ch"])
        print("Đã xóa câu hỏi.")


ACTIONS = {
    "1": play,
    "2": show_leaderboard,
    "3": show_history,
    "4": show_questions,
    "5": add_question,
    "6": update_question,
    "7": delete_question,
}


def main():
    try:
        conn = connect()
    except mysql.connector.Error as err:
        print(f"Lỗi kết nối MySQL: {err}")
        sys.exit(1)

    game = GameDoVui(conn)
    try:
        while True:
            print(MENU)
            choice = input("Chọn chức năng: ").strip()
            if choice == "0":
                break
            action = ACTIONS.get(choice)
            if action is None:
                print("Lựa chọn không hợp lệ.")
                continue
            try:
                action(game)
            except mysql.connector.Error as err:
                print(f"Lỗi MySQL: {err}")
                if not conn.is_connected():
                    sys.exit(1)
    except (KeyboardInterrupt, EOFError):
        print()
    finally:
        conn.close()
    print("Tạm biệt!")


if __name__ == "__main__":
    main()
