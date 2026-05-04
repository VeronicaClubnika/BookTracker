import tkinter as tk
from tkinter import ttk, messagebox
import json
import os
import random

class RandomTaskGenerator:
    def __init__(self, root):
        self.root = root
        self.root.title("Random Task Generator")
        self.root.geometry("600x500")

        # Предопределённые задачи с типами
        self.predefined_tasks = [
            {"task": "Прочитать статью", "type": "учёба"},
            {"task": "Сделать зарядку", "type": "спорт"},
            {"task": "Написать отчёт", "type": "работа"},
            {"task": "Изучить новую тему", "type": "учёба"},
            {"task": "Пробежка в парке", "type": "спорт"},
            {"task": "Проверить почту", "type": "работа"}
        ]

        # Загрузка истории
        self.history = self.load_history()

        self.setup_ui()

    def setup_ui(self):
        # Кнопка генерации задачи
        self.generate_btn = ttk.Button(self.root, text="Сгенерировать задачу", command=self.generate_random_task)
        self.generate_btn.pack(pady=10)

        # Отображение текущей задачи
        self.current_task_label = ttk.Label(self.root, text="Нажмите кнопку для генерации задачи", wraplength=500)
        self.current_task_label.pack(pady=10)

        # Поле для добавления новой задачи
        ttk.Label(self.root, text="Добавить новую задачу:").pack(pady=5)
        self.new_task_entry = ttk.Entry(self.root, width=50)
        self.new_task_entry.pack(pady=5)

        # Выбор типа задачи
        ttk.Label(self.root, text="Тип задачи:").pack(pady=5)
        self.task_type = ttk.Combobox(self.root, values=["учёба", "спорт", "работа"])
        self.task_type.pack(pady=5)

        # Кнопка добавления задачи
        self.add_task_btn = ttk.Button(self.root, text="Добавить задачу", command=self.add_new_task)
        self.add_task_btn.pack(pady=5)

        # Фильтрация по типу
        ttk.Label(self.root, text="Фильтр по типу:").pack(pady=5)
        self.filter_type = ttk.Combobox(self.root, values=["все", "учёба", "спорт", "работа"], state="readonly")
        self.filter_type.set("все")
        self.filter_type.pack(pady=5)
        self.filter_btn = ttk.Button(self.root, text="Применить фильтр", command=self.refresh_history_list)
        self.filter_btn.pack(pady=5)

        # Список истории
        ttk.Label(self.root, text="История сгенерированных задач:").pack(pady=10)
        self.history_listbox = tk.Listbox(self.root, height=12, width=70)
        self.history_listbox.pack(pady=10, padx=20, fill="both", expand=True)

        # Заполнение списка истории
        self.refresh_history_list()


    def load_history(self):
        if os.path.exists("task_history.json"):
            with open("task_history.json", "r", encoding="utf-8") as f:
                return json.load(f)
        return []

    def save_history(self):
        with open("task_history.json", "w", encoding="utf-8") as f:
            json.dump(self.history, f, ensure_ascii=False, indent=2)

    def add_to_history(self, task, task_type):
        record = {
            "task": task,
            "type": task_type,
            "timestamp": self.get_current_time()
        }
        self.history.append(record)
        self.save_history()
        self.refresh_history_list()

    def get_current_time(self):
        from datetime import datetime
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def generate_random_task(self):
        # Объединяем предопределённые и пользовательские задачи
        all_tasks = self.predefined_tasks + self.history

        if not all_tasks:
            messagebox.showwarning("Предупреждение", "Нет задач для генерации")
            return

        selected_task = random.choice(all_tasks)
        task_text = selected_task["task"]
        task_type = selected_task["type"]

        self.current_task_label.config(text=f"Задача: {task_text}\nТип: {task_type}")
        self.add_to_history(task_text, task_type)

    def refresh_history_list(self):
        self.history_listbox.delete(0, tk.END)

        filter_type = self.filter_type.get()

        for record in self.history:
            if filter_type == "все" or record["type"] == filter_type:
                display_text = f"{record['timestamp']} | {record['task']} ({record['type']})"
                self.history_listbox.insert(tk.END, display_text)

    def add_new_task(self):
        new_task = self.new_task_entry.get().strip()
        task_type = self.task_type.get()

        # Валидация: не пустая строка и выбран тип
        if not new_task:
            messagebox.showerror("Ошибка", "Задача не может быть пустой")
            return

        if not task_type:
            messagebox.showerror("Ошибка", "Выберите тип задачи")
            return

        # Добавляем в предопределённые задачи
        self.predefined_tasks.append({"task": new_task, "type": task_type})
        self.new_task_entry.delete(0, tk.END)
        messagebox.showinfo("Успех", "Задача добавлена в список предопределённых")

if __name__ == "__main__":
    root = tk.Tk()
    app = RandomTaskGenerator(root)
    root.mainloop()




