-- Quiz game database: 3 tables + sample questions
SET NAMES utf8mb4;

CREATE DATABASE GameDoVui
    CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

USE GameDoVui;

CREATE TABLE nguoi_choi (
    id_nc INT AUTO_INCREMENT PRIMARY KEY,
    ten   VARCHAR(50) NOT NULL UNIQUE
);

CREATE TABLE cau_hoi (
    id_ch    INT AUTO_INCREMENT PRIMARY KEY,
    noi_dung VARCHAR(255) NOT NULL,
    lua_a    VARCHAR(100) NOT NULL,
    lua_b    VARCHAR(100) NOT NULL,
    lua_c    VARCHAR(100) NOT NULL,
    lua_d    VARCHAR(100) NOT NULL,
    dap_an   ENUM('A', 'B', 'C', 'D') NOT NULL
);

-- One row per finished game
CREATE TABLE luot_choi (
    id_lc     INT AUTO_INCREMENT PRIMARY KEY,
    id_nc     INT      NOT NULL,
    so_cau    INT      NOT NULL,
    so_dung   INT      NOT NULL,
    diem      INT      NOT NULL,
    ngay_choi DATETIME NOT NULL,
    FOREIGN KEY (id_nc) REFERENCES nguoi_choi (id_nc)
);

INSERT INTO cau_hoi (noi_dung, lua_a, lua_b, lua_c, lua_d, dap_an) VALUES
    ('Thủ đô của Việt Nam là gì?', 'Huế', 'Hà Nội', 'Đà Nẵng', 'TP.HCM', 'B'),
    ('Đỉnh núi cao nhất Việt Nam?', 'Fansipan', 'Bà Đen', 'Langbiang', 'Ba Vì', 'A'),
    ('Hành tinh nào gần Mặt Trời nhất?', 'Sao Kim', 'Trái Đất', 'Sao Hỏa', 'Sao Thủy', 'D'),
    ('Hành tinh lớn nhất trong hệ Mặt Trời?', 'Sao Thổ', 'Trái Đất', 'Sao Mộc', 'Sao Hỏa', 'C'),
    ('Công thức hóa học của nước?', 'CO2', 'H2O', 'O2', 'NaCl', 'B'),
    ('Đại dương lớn nhất thế giới?', 'Thái Bình Dương', 'Đại Tây Dương', 'Ấn Độ Dương', 'Bắc Băng Dương', 'A'),
    ('Tác giả của Truyện Kiều là ai?', 'Nguyễn Trãi', 'Hồ Xuân Hương', 'Nguyễn Du', 'Tố Hữu', 'C'),
    ('Thủ đô của Nhật Bản?', 'Osaka', 'Kyoto', 'Seoul', 'Tokyo', 'D'),
    ('Một năm nhuận có bao nhiêu ngày?', '364', '365', '366', '367', 'C'),
    ('Căn bậc hai của 144 là bao nhiêu?', '12', '14', '16', '24', 'A'),
    ('Con nhện có mấy chân?', '6', '8', '10', '12', 'B'),
    ('Trong Python, từ khóa nào dùng để định nghĩa hàm?', 'func', 'function', 'define', 'def', 'D'),
    ('Lệnh SQL nào dùng để lấy dữ liệu?', 'SELECT', 'INSERT', 'UPDATE', 'DELETE', 'A'),
    ('Trong Python, len("abc") trả về bao nhiêu?', '2', '3', '4', 'Báo lỗi', 'B'),
    ('Khóa chính trong SQL được khai báo bằng?', 'FOREIGN KEY', 'UNIQUE', 'PRIMARY KEY', 'INDEX', 'C');
