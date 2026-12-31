"""Data access of the quiz game: all SQL statements live here."""

from datetime import datetime

POINTS_PER_QUESTION = 10
QUESTION_COLUMNS = "id_ch, noi_dung, lua_a, lua_b, lua_c, lua_d, dap_an"


class GameDoVui:
    def __init__(self, conn):
        self.__conn = conn

    # ----- helpers -----
    def __query(self, sql, params=()):
        """Run a SELECT and return the rows as a list of dicts."""
        with self.__conn.cursor(dictionary=True) as cursor:
            cursor.execute(sql, params)
            return cursor.fetchall()

    def __execute(self, sql, params=()):
        """Run INSERT/UPDATE/DELETE and return the new id (if any)."""
        with self.__conn.cursor() as cursor:
            cursor.execute(sql, params)
            return cursor.lastrowid

    # ----- playing -----
    def get_or_create_player(self, ten):
        """Return the player with this name, creating it on the first game."""
        rows = self.__query("SELECT id_nc, ten FROM nguoi_choi WHERE ten = %s", (ten,))
        if rows:
            return rows[0]
        id_nc = self.__execute("INSERT INTO nguoi_choi (ten) VALUES (%s)", (ten,))
        return {"id_nc": id_nc, "ten": ten}

    def random_questions(self, count):
        return self.__query(
            f"SELECT {QUESTION_COLUMNS} FROM cau_hoi ORDER BY RAND() LIMIT %s", (count,)
        )

    def save_result(self, id_nc, so_cau, so_dung):
        """Save a finished game and return its score."""
        diem = so_dung * POINTS_PER_QUESTION
        self.__execute(
            "INSERT INTO luot_choi (id_nc, so_cau, so_dung, diem, ngay_choi) "
            "VALUES (%s, %s, %s, %s, %s)",
            (id_nc, so_cau, so_dung, diem, datetime.now()),
        )
        return diem

    # ----- statistics -----
    def leaderboard(self, limit=10):
        return self.__query(
            "SELECT nc.ten, MAX(lc.diem) AS diem_cao, COUNT(*) AS so_luot "
            "FROM luot_choi lc JOIN nguoi_choi nc ON nc.id_nc = lc.id_nc "
            "GROUP BY nc.id_nc, nc.ten ORDER BY diem_cao DESC, so_luot, nc.ten LIMIT %s",
            (limit,),
        )

    def history(self, ten):
        return self.__query(
            "SELECT lc.ngay_choi, lc.so_dung, lc.so_cau, lc.diem "
            "FROM luot_choi lc JOIN nguoi_choi nc ON nc.id_nc = lc.id_nc "
            "WHERE nc.ten = %s ORDER BY lc.id_lc DESC",
            (ten,),
        )

    # ----- question management -----
    def list_questions(self):
        return self.__query(f"SELECT {QUESTION_COLUMNS} FROM cau_hoi ORDER BY id_ch")

    def get_question(self, id_ch):
        rows = self.__query(f"SELECT {QUESTION_COLUMNS} FROM cau_hoi WHERE id_ch = %s", (id_ch,))
        return rows[0] if rows else None

    def add_question(self, noi_dung, lua_a, lua_b, lua_c, lua_d, dap_an):
        return self.__execute(
            "INSERT INTO cau_hoi (noi_dung, lua_a, lua_b, lua_c, lua_d, dap_an) "
            "VALUES (%s, %s, %s, %s, %s, %s)",
            (noi_dung, lua_a, lua_b, lua_c, lua_d, dap_an),
        )

    def update_question(self, id_ch, noi_dung, lua_a, lua_b, lua_c, lua_d, dap_an):
        self.__execute(
            "UPDATE cau_hoi SET noi_dung = %s, lua_a = %s, lua_b = %s, lua_c = %s, "
            "lua_d = %s, dap_an = %s WHERE id_ch = %s",
            (noi_dung, lua_a, lua_b, lua_c, lua_d, dap_an, id_ch),
        )

    def delete_question(self, id_ch):
        self.__execute("DELETE FROM cau_hoi WHERE id_ch = %s", (id_ch,))
