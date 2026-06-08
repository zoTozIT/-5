# -*- coding: utf-8 -*-
"""
Напоминалка (ToDo).

Задачи хранятся в текстовом файле tasks.txt в формате:
    ГГГГ-ММ-ДД;Название задачи
Строки, начинающиеся с '#', и пустые строки игнорируются.

Программа сравнивает дату каждой задачи с сегодняшней и раскрашивает её:
    - просроченные (дата уже прошла)    -> красный   ("Прошло N дней от ...")
    - текущие (дата = сегодня)          -> жёлтый    ("Прямо щаз происходит ...")
    - будущие (дата ещё впереди)        -> серый     ("Осталось N дней до ...")
"""

import os
import tkinter as tk
from datetime import date

TASKS_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tasks.txt")

# Цвета для трёх категорий задач
COLOR_PAST = "#ff2a2a"     # просроченные — красный
COLOR_TODAY = "#ffd400"    # сегодняшние — жёлтый
COLOR_FUTURE = "#9a9a9a"   # будущие — серый
COLOR_BG = "black"


def plural_days(n):
    """Возвращает правильную форму слова 'день' для числа n."""
    n = abs(n)
    if 11 <= n % 100 <= 14:
        return "дней"
    last = n % 10
    if last == 1:
        return "день"
    if 2 <= last <= 4:
        return "дня"
    return "дней"


def load_tasks(path):
    """Читает задачи из файла. Возвращает список кортежей (дата, название)."""
    tasks = []
    if not os.path.exists(path):
        return tasks
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if ";" not in line:
                continue
            date_str, name = line.split(";", 1)
            try:
                y, m, d = map(int, date_str.strip().split("-"))
                task_date = date(y, m, d)
            except ValueError:
                continue  # пропускаем строки с неверной датой
            tasks.append((task_date, name.strip()))
    return tasks


def build_line(task_date, name, today):
    """Формирует текст и цвет для одной задачи."""
    delta = (task_date - today).days
    if delta < 0:
        n = -delta
        text = "Прошло {0} {1} от {2}".format(n, plural_days(n), name)
        return text, COLOR_PAST
    elif delta == 0:
        text = "Прямо щаз происходит {0}".format(name)
        return text, COLOR_TODAY
    else:
        word = "Остался" if (delta % 10 == 1 and delta % 100 != 11) else "Осталось"
        text = "{0} {1} {2} до {3}".format(word, delta, plural_days(delta), name)
        return text, COLOR_FUTURE


def main():
    today = date.today()
    tasks = load_tasks(TASKS_FILE)

    # Сортируем: сначала просроченные, потом сегодня, потом будущие
    tasks.sort(key=lambda t: t[0])

    root = tk.Tk()
    root.title("Что мне делать, как мне жить?")
    root.configure(bg=COLOR_BG)
    root.geometry("605x440")

    # Заголовок
    tk.Label(
        root,
        text="Мои текущие задачи",
        bg=COLOR_BG,
        fg=COLOR_TODAY,
        font=("Times New Roman", 32, "bold italic underline"),
    ).pack(pady=(20, 25))

    if not tasks:
        tk.Label(
            root,
            text="Задач нет. Добавьте их в файл tasks.txt",
            bg=COLOR_BG,
            fg=COLOR_FUTURE,
            font=("Arial", 14),
        ).pack(anchor="w", padx=30)

    for task_date, name in tasks:
        text, color = build_line(task_date, name, today)
        tk.Label(
            root,
            text=text,
            bg=COLOR_BG,
            fg=color,
            font=("Arial", 14),
            anchor="w",
        ).pack(anchor="w", padx=30, pady=2)

    root.mainloop()


if __name__ == "__main__":
    main()
