import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import json
from datetime import datetime

class ExpenseTracker:
    def __init__(self, root):
        self.root = root
        self.root.title("Expense Tracker")
        self.data = []
        self.load_data()

        # Поля ввода
        self.create_widgets()
        self.update_table()

    def create_widgets(self):
        # Сумма
        tk.Label(self.root, text="Сумма:").grid(row=0, column=0, padx=5, pady=5)
        self.entry_sum = tk.Entry(self.root)
        self.entry_sum.grid(row=0, column=1, padx=5, pady=5)

        # Категория
        tk.Label(self.root, text="Категория:").grid(row=1, column=0, padx=5, pady=5)
        self.category_var = tk.StringVar()
        self.category_entry = ttk.Combobox(
            self.root,
            textvariable=self.category_var,
            values=["Еда", "Транспорт", "Развлечения", "Прочее"]
        )
        self.category_entry.grid(row=1, column=1, padx=5, pady=5)

        # Дата
        tk.Label(self.root, text="Дата:").grid(row=2, column=0, padx=5, pady=5)
        self.date_var = tk.StringVar()
        self.date_entry = tk.Entry(self.root, textvariable=self.date_var)
        self.date_entry.grid(row=2, column=1, padx=5, pady=5)

        # Кнопка добавления
        tk.Button(self.root, text="Добавить расход", command=self.add_expense).grid(
            row=3, column=0, columnspan=2, pady=10
        )

        # Таблица расходов
        self.tree = ttk.Treeview(self.root, columns=("sum", "category", "date"), show="headings")
        self.tree.heading("sum", text="Сумма")
        self.tree.heading("category", text="Категория")
        self.tree.heading("date", text="Дата")
        self.tree.grid(row=4, column=0, columnspan=2, padx=5, pady=5)

        # Фильтры
        ttk.Label(self.root, text="Фильтр по категории:").grid(row=5, column=0, padx=5)
        self.filter_cat = ttk.Combobox(
            self.root,
            values=["Все"] + ["Еда", "Транспорт", "Развлечения", "Прочее"],
            state="readonly"
        )
        self.filter_cat.current(0)
        self.filter_cat.grid(row=5, column=1, padx=5)

        ttk.Label(self.root, text="Период:").grid(row=6, column=0, padx=5)
        self.start_date = tk.Entry(self.root)
        self.start_date.grid(row=6, column=1, sticky="ew")

        ttk.Label(self.root, text="по").grid(row=6, column=2, padx=5)

        self.end_date = tk.Entry(self.root)
        self.end_date.grid(row=6, column=3, sticky="ew")

        tk.Button(self.root, text="Фильтровать", command=self.apply_filter).grid(
            row=7, column=0, columnspan=4, pady=5
        )

    def add_expense(self):
        try:
            sum_value = float(self.entry_sum.get())
            if sum_value <= 0:
                raise ValueError("Сумма должна быть положительной")
            category = self.category_var.get()
            date = self.date_var.get()
            datetime.strptime(date, "%Y-%m-%d")  # проверка формата

            self.data.append({
                "sum": sum_value,
                "category": category,
                "date": date
            })
            self.save_data()
            self.update_table()
            self.clear_inputs()
        except Exception as e:
            messagebox.showerror("Ошибка", str(e))

    def update_table(self):
        for i in self.tree.get_children():
            self.tree.delete(i)

        for item in self.data:
            self.tree.insert("", "end", values=(item["sum"], item["category"], item["date"]))

    def clear_inputs(self):
        self.entry_sum.delete(0, "end")
        self.category_entry.set("")
        self.date_entry.delete(0, "end")

    def save_data(self):
        with open("data.json", "w", encoding="utf-8") as f:
            json.dump(self.data, f, ensure_ascii=False)

    def load_data(self):
        try:
            with open("data.json", "r", encoding="utf-8") as f:
                self.data = json.load(f)
        except FileNotFoundError:
            self.data = []

    def apply_filter(self):
        cat = self.filter_cat.get()
        start = self.start_date.get()
        end = self.end_date.get()

        filtered = self.data

        if cat != "Все":
            filtered = [x for x in filtered if x["category"] == cat]

        if start:
            filtered = [x for x in filtered if x["date"] >= start]

        if end:
            filtered = [x for x in filtered if x["date"] <= end]

        for i in self.tree.get_children():
            self.tree.delete(i)

        for item in filtered:
            self.tree.insert("", "end", values=(item["sum"], item["category"], item["date"]))
