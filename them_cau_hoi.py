"""Add more sample questions. Run with: python them_cau_hoi.py

Safe to run several times: questions that already exist are skipped.
"""

from database import connect
from game import GameDoVui

# (question, A, B, C, D, correct answer)
QUESTIONS = [
    # Geography
    ("Quốc gia nào có diện tích lớn nhất thế giới?", "Canada", "Trung Quốc", "Nga", "Mỹ", "C"),
    ("Thủ đô của Úc là gì?", "Sydney", "Canberra", "Melbourne", "Perth", "B"),
    ("Thủ đô của Thái Lan là gì?", "Bangkok", "Chiang Mai", "Phuket", "Pattaya", "A"),
    ("Đỉnh núi cao nhất thế giới so với mực nước biển?", "K2", "Phú Sĩ", "Kilimanjaro", "Everest", "D"),
    ("Kim tự tháp Giza nằm ở nước nào?", "Mexico", "Ai Cập", "Hy Lạp", "Ấn Độ", "B"),
    ("Tháp Eiffel nằm ở thành phố nào?", "London", "Rome", "Paris", "Berlin", "C"),
    ("Vịnh Hạ Long thuộc tỉnh nào?", "Quảng Ninh", "Thanh Hóa", "Nghệ An", "Khánh Hòa", "A"),
    # Vietnamese history and literature
    ("Chiến thắng Điện Biên Phủ diễn ra năm nào?", "1945", "1968", "1975", "1954", "D"),
    ("Bác Hồ đọc Tuyên ngôn Độc lập ngày nào?", "30/4/1975", "2/9/1945", "19/8/1945", "7/5/1954", "B"),
    ("Ai lãnh đạo trận Bạch Đằng năm 938?", "Ngô Quyền", "Lê Lợi", "Quang Trung", "Lý Thường Kiệt", "A"),
    ("Vua nào dời đô từ Hoa Lư về Thăng Long?", "Lê Thái Tổ", "Trần Thái Tông", "Lý Thái Tổ", "Gia Long", "C"),
    ("Tác giả của truyện 'Dế Mèn phiêu lưu ký'?", "Nam Cao", "Kim Lân", "Ngô Tất Tố", "Tô Hoài", "D"),
    ("Tác giả của truyện ngắn 'Chí Phèo'?", "Nam Cao", "Vũ Trọng Phụng", "Thạch Lam", "Nguyễn Tuân", "A"),
    # Science
    ("Ký hiệu hóa học của vàng?", "Ag", "Au", "Fe", "Cu", "B"),
    ("Khí nào chiếm tỉ lệ lớn nhất trong không khí?", "Oxy", "CO2", "Hydro", "Nitơ", "D"),
    ("Cây xanh hấp thụ khí nào để quang hợp?", "Oxy", "Nitơ", "CO2", "Heli", "C"),
    ("Ở áp suất thường, nước sôi ở bao nhiêu độ C?", "90", "100", "110", "120", "B"),
    ("Người trưởng thành thường có bao nhiêu chiếc xương?", "206", "150", "306", "412", "A"),
    ("Động vật nào lớn nhất thế giới?", "Voi châu Phi", "Cá mập voi", "Hươu cao cổ", "Cá voi xanh", "D"),
    ("Ai là người đưa ra thuyết tương đối?", "Newton", "Galileo", "Einstein", "Edison", "C"),
    # Maths
    ("Tổng ba góc trong một tam giác bằng bao nhiêu độ?", "90", "180", "270", "360", "B"),
    ("Số nguyên tố nhỏ nhất là số nào?", "0", "1", "3", "2", "D"),
    ("15% của 200 là bao nhiêu?", "30", "15", "20", "35", "A"),
    ("2 mũ 10 bằng bao nhiêu?", "512", "1000", "1024", "2048", "C"),
    # Computing
    ("1 byte bằng bao nhiêu bit?", "4", "16", "32", "8", "D"),
    ("CPU là viết tắt của cụm từ nào?", "Central Processing Unit", "Computer Power Unit",
     "Core Program Utility", "Central Program User", "A"),
    ("Ngôn ngữ nào dùng để định dạng giao diện trang web?", "SQL", "CSS", "Python", "C", "B"),
    ("Trong Python, 7 // 2 bằng bao nhiêu?", "3.5", "4", "3", "1", "C"),
    ("Trong Python, 7 % 2 bằng bao nhiêu?", "1", "3", "0", "3.5", "A"),
    ("Trong Python, kiểu dữ liệu nào không thể thay đổi (immutable)?", "list", "dict", "set", "tuple", "D"),
    ("Trong Python, phần tử đầu tiên của list có chỉ số mấy?", "1", "0", "-1", "2", "B"),
    ("Mệnh đề SQL nào dùng để lọc dòng theo điều kiện?", "ORDER BY", "GROUP BY", "WHERE", "LIMIT", "C"),
    ("Hàm SQL nào dùng để đếm số dòng?", "COUNT", "SUM", "AVG", "MAX", "A"),
    # Sports
    ("Một đội bóng đá có bao nhiêu cầu thủ trên sân khi bắt đầu trận?", "9", "10", "12", "11", "D"),
    ("World Cup bóng đá nam được tổ chức mấy năm một lần?", "2", "4", "3", "5", "B"),
]


def main():
    conn = connect()
    try:
        game = GameDoVui(conn)
        existing = {question["noi_dung"] for question in game.list_questions()}
        new_questions = [q for q in QUESTIONS if q[0] not in existing]
        for question in new_questions:
            game.add_question(*question)
        print(f"Đã thêm {len(new_questions)} câu hỏi, tổng cộng {len(game.list_questions())} câu.")
    finally:
        conn.close()


if __name__ == "__main__":
    main()
