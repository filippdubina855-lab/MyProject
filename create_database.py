import sqlite3

db = sqlite3.connect("MyStat.db")
cursor = db.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS Пользователи (
    ID INTEGER PRIMARY KEY AUTOINCREMENT,
    Логин TEXT,
    Пароль TEXT,
    ФИО TEXT,
    Группа TEXT,
    Адрес TEXT,
    СреднийБалл REAL
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS ДомашниеЗадания (
    ID INTEGER PRIMARY KEY AUTOINCREMENT,
    ПользовательID INTEGER,
    Предмет TEXT,
    Задание TEXT,
    ДатаСдачи TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS Оплата (
    ID INTEGER PRIMARY KEY AUTOINCREMENT,
    ПользовательID INTEGER,
    Сумма REAL,
    Статус TEXT,
    ДатаОплаты TEXT
)
""")

db.commit()
db.close()