import tkinter as tk
from tkinter import messagebox
import sqlite3

import create_database

db = sqlite3.connect("MyStat.db")
cursor = db.cursor()


def login():
    login = login_entry.get()
    password = password_entry.get()

    cursor.execute(
        "SELECT * FROM Пользователи WHERE Логин=? AND Пароль=?",
        (login, password)
    )

    user = cursor.fetchone()

    if user:
        show_account(user)
    else:
        messagebox.showerror("Ошибка", "Неверный логин или пароль!")


def show_account(user):
    login_window.destroy()

    window = tk.Tk()
    window.title("MyStat — Личный кабинет")
    window.geometry("600x450")

    tk.Label(
        window,
        text="ЛИЧНЫЙ КАБИНЕТ MyStat",
        font=("Arial", 20, "bold")
    ).pack(pady=20)

    tk.Label(
        window,
        text=f"ФИО: {user[3]}\n"
             f"Группа: {user[4]}\n"
             f"Адрес: {user[5]}\n"
             f"Средний балл: {user[6]}",
        font=("Arial", 14),
        justify="left"
    ).pack(pady=20)

    def homework():
        cursor.execute(
            "SELECT Предмет, Задание, ДатаСдачи "
            "FROM ДомашниеЗадания WHERE ПользовательID=?",
            (user[0],)
        )

        tasks = cursor.fetchall()

        text = "ДОМАШНИЕ ЗАДАНИЯ\n\n"

        for task in tasks:
            text += (
                f"Предмет: {task[0]}\n"
                f"Задание: {task[1]}\n"
                f"Дата сдачи: {task[2]}\n\n"
            )

        messagebox.showinfo("Домашние задания", text)

    def payment():
        cursor.execute(
            "SELECT Сумма, Статус, ДатаОплаты "
            "FROM Оплата WHERE ПользовательID=?",
            (user[0],)
        )

        payments = cursor.fetchall()

        text = "ОПЛАТА ЗА ОБУЧЕНИЕ\n\n"

        for p in payments:
            text += (
                f"Сумма: {p[0]} тг\n"
                f"Статус: {p[1]}\n"
                f"Дата оплаты: {p[2]}\n\n"
            )

        messagebox.showinfo("Оплата", text)

    tk.Button(
        window,
        text="Домашние задания",
        width=25,
        command=homework
    ).pack(pady=10)

    tk.Button(
        window,
        text="Оплата за обучение",
        width=25,
        command=payment
    ).pack(pady=10)

    tk.Button(
        window,
        text="Выход",
        width=25,
        command=window.destroy
    ).pack(pady=10)

    window.mainloop()


login_window = tk.Tk()
login_window.title("MyStat — Вход")
login_window.geometry("450x300")

tk.Label(
    login_window,
    text="MyStat",
    font=("Arial", 26, "bold")
).pack(pady=25)

tk.Label(login_window, text="Логин").pack()
login_entry = tk.Entry(login_window, width=30)
login_entry.pack(pady=5)

tk.Label(login_window, text="Пароль").pack()
password_entry = tk.Entry(login_window, width=30, show="*")
password_entry.pack(pady=5)

tk.Button(
    login_window,
    text="Войти",
    width=20,
    command=login
).pack(pady=20)

login_window.mainloop()

db.close()