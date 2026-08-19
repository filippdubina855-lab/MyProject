import tkinter as tk
from tkinter import messagebox
import sqlite3

db = sqlite3.connect("MyStat.db")
cursor = db.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS Пользователи (
    ID INTEGER PRIMARY KEY AUTOINCREMENT,
    Логин TEXT NOT NULL,
    Пароль TEXT NOT NULL,
    ФИО TEXT NOT NULL,
    Группа TEXT NOT NULL,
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

cursor.execute(
    "SELECT * FROM Пользователи WHERE Логин = ?",
    ("student1",)
)

if cursor.fetchone() is None:
    cursor.execute("""
    INSERT INTO Пользователи
    (Логин, Пароль, ФИО, Группа, Адрес, СреднийБалл)
    VALUES (?, ?, ?, ?, ?, ?)
    """, (
        "student1",
        "1234",
        "Иванов Иван Иванович",
        "ИС-21",
        "г. Актобе",
        4.5
    ))

    user_id = cursor.lastrowid

    cursor.execute("""
    INSERT INTO ДомашниеЗадания
    (ПользовательID, Предмет, Задание, ДатаСдачи)
    VALUES (?, ?, ?, ?)
    """, (
        user_id,
        "Информатика",
        "Создать личный кабинет MyStat",
        "25.08.2026"
    ))

    cursor.execute("""
    INSERT INTO Оплата
    (ПользовательID, Сумма, Статус, ДатаОплаты)
    VALUES (?, ?, ?, ?)
    """, (
        user_id,
        150000,
        "Не оплачено",
        "-"
    ))

db.commit()

def personal_account(user):
    login_window.destroy()

    window = tk.Tk()
    window.title("MyStat — Личный кабинет")
    window.geometry("700x500")
    window.resizable(False, False)

    tk.Label(
        window,
        text="ЛИЧНЫЙ КАБИНЕТ MyStat",
        font=("Arial", 22, "bold")
    ).pack(pady=20)

    info_frame = tk.Frame(window)
    info_frame.pack(pady=10)

    tk.Label(
        info_frame,
        text="ФИО:",
        font=("Arial", 14, "bold")
    ).grid(row=0, column=0, sticky="w", pady=8)

    tk.Label(
        info_frame,
        text=user[3],
        font=("Arial", 14)
    ).grid(row=0, column=1, sticky="w", padx=20)

    tk.Label(
        info_frame,
        text="Группа:",
        font=("Arial", 14, "bold")
    ).grid(row=1, column=0, sticky="w", pady=8)

    tk.Label(
        info_frame,
        text=user[4],
        font=("Arial", 14)
    ).grid(row=1, column=1, sticky="w", padx=20)

    tk.Label(
        info_frame,
        text="Адрес:",
        font=("Arial", 14, "bold")
    ).grid(row=2, column=0, sticky="w", pady=8)

    tk.Label(
        info_frame,
        text=user[5],
        font=("Arial", 14)
    ).grid(row=2, column=1, sticky="w", padx=20)

    tk.Label(
        info_frame,
        text="Средний балл:",
        font=("Arial", 14, "bold")
    ).grid(row=3, column=0, sticky="w", pady=8)

    tk.Label(
        info_frame,
        text=user[6],
        font=("Arial", 14)
    ).grid(row=3, column=1, sticky="w", padx=20)

    def homework():
        hw = tk.Toplevel(window)
        hw.title("Домашние задания")
        hw.geometry("600x400")

        tk.Label(
            hw,
            text="ДОМАШНИЕ ЗАДАНИЯ",
            font=("Arial", 20, "bold")
        ).pack(pady=20)

        cursor.execute("""
        SELECT Предмет, Задание, ДатаСдачи
        FROM ДомашниеЗадания
        WHERE ПользовательID = ?
        """, (user[0],))

        tasks = cursor.fetchall()

        for task in tasks:
            text = (
                "Предмет: " + task[0] +
                "\nЗадание: " + task[1] +
                "\nДата сдачи: " + task[2]
            )

            tk.Label(
                hw,
                text=text,
                font=("Arial", 12),
                justify="left",
                anchor="w"
            ).pack(fill="x", padx=30, pady=10)

    def payment():
        pay = tk.Toplevel(window)
        pay.title("Оплата за обучение")
        pay.geometry("500x300")

        tk.Label(
            pay,
            text="ОПЛАТА ЗА ОБУЧЕНИЕ",
            font=("Arial", 20, "bold")
        ).pack(pady=25)

        cursor.execute("""
        SELECT Сумма, Статус, ДатаОплаты
        FROM Оплата
        WHERE ПользовательID = ?
        """, (user[0],))

        payments = cursor.fetchall()

        for p in payments:
            tk.Label(
                pay,
                text=f"Сумма: {p[0]} тг\n"
                     f"Статус: {p[1]}\n"
                     f"Дата оплаты: {p[2]}",
                font=("Arial", 14)
            ).pack(pady=15)

    tk.Button(
        window,
        text="Домашние задания",
        font=("Arial", 13),
        width=25,
        command=homework
    ).pack(pady=8)

    tk.Button(
        window,
        text="Оплата за обучение",
        font=("Arial", 13),
        width=25,
        command=payment
    ).pack(pady=8)

    tk.Button(
        window,
        text="Выход",
        font=("Arial", 13),
        width=25,
        command=window.destroy
    ).pack(pady=20)

    window.mainloop()

def login():
    login = login_entry.get()
    password = password_entry.get()

    cursor.execute("""
    SELECT *
    FROM Пользователи
    WHERE Логин = ? AND Пароль = ?
    """, (login, password))

    user = cursor.fetchone()

    if user:
        personal_account(user)
    else:
        messagebox.showerror(
            "Ошибка",
            "Неверный логин или пароль!"
        )

login_window = tk.Tk()
login_window.title("MyStat — Вход")
login_window.geometry("500x350")
login_window.resizable(False, False)

tk.Label(
    login_window,
    text="MyStat",
    font=("Arial", 28, "bold")
).pack(pady=30)

tk.Label(
    login_window,
    text="Логин",
    font=("Arial", 14)
).pack()

login_entry = tk.Entry(
    login_window,
    font=("Arial", 14),
    width=30
)
login_entry.pack(pady=8)

tk.Label(
    login_window,
    text="Пароль",
    font=("Arial", 14)
).pack()

password_entry = tk.Entry(
    login_window,
    font=("Arial", 14),
    width=30,
    show="*"
)
password_entry.pack(pady=8)

tk.Button(
    login_window,
    text="Войти",
    font=("Arial", 14, "bold"),
    width=20,
    command=login
).pack(pady=25)

login_window.mainloop()

db.close()  