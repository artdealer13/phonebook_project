#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Задача 145: GUI для управления тестовыми оценками
Создает графический интерфейс для ввода имен студентов и их оценок
с сохранением в базу данных SQL TestScores.
"""

import tkinter as tk
from tkinter import messagebox
import sqlite3


class TestScoresApp:
    """Приложение для управления тестовыми оценками студентов"""
    
    def __init__(self, master):
        """Инициализация GUI приложения"""
        self.master = master
        master.title("TestScores")
        master.geometry("500x250")
        master.resizable(False, False)
        
        # Создание базы данных при запуске
        self.create_database()
        
        # Создание интерфейса
        self.create_widgets()
    
    def create_database(self):
        """Создает базу данных TestScores"""
        with sqlite3.connect("TestScores.db") as conn:
            cursor = conn.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS Scores (
                    ScoreID INTEGER PRIMARY KEY AUTOINCREMENT,
                    StudentName TEXT NOT NULL,
                    Grade TEXT NOT NULL
                )
            """)
            conn.commit()
    
    def create_widgets(self):
        """Создает элементы интерфейса"""
        
        # Отступ сверху
        tk.Label(self.master, text="").pack(pady=10)
        
        # Фрейм для ввода имени студента
        frame_name = tk.Frame(self.master)
        frame_name.pack(pady=10, padx=20, fill=tk.X)
        
        label_name = tk.Label(frame_name, text="Enter student's name:", width=20, anchor='w')
        label_name.pack(side=tk.LEFT, padx=(20, 5))
        
        self.entry_name = tk.Entry(frame_name, width=40)
        self.entry_name.pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
        
        # Фрейм для ввода оценки
        frame_grade = tk.Frame(self.master)
        frame_grade.pack(pady=10, padx=20, fill=tk.X)
        
        label_grade = tk.Label(frame_grade, text="Enter student's grade:", width=20, anchor='w')
        label_grade.pack(side=tk.LEFT, padx=(20, 5))
        
        self.entry_grade = tk.Entry(frame_grade, width=40)
        self.entry_grade.pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
        
        # Фрейм для кнопок
        frame_buttons = tk.Frame(self.master)
        frame_buttons.pack(pady=30)
        
        # Кнопка Add
        btn_add = tk.Button(frame_buttons, text="Add", width=15, command=self.add_score)
        btn_add.pack(side=tk.LEFT, padx=10)
        
        # Кнопка Clear
        btn_clear = tk.Button(frame_buttons, text="Clear", width=15, command=self.clear_fields)
        btn_clear.pack(side=tk.LEFT, padx=10)
    
    def add_score(self):
        """Добавляет запись в базу данных"""
        name = self.entry_name.get().strip()
        grade = self.entry_grade.get().strip()
        
        if not name or not grade:
            messagebox.showwarning("Предупреждение", "Пожалуйста, заполните все поля!")
            return
        
        try:
            with sqlite3.connect("TestScores.db") as conn:
                cursor = conn.cursor()
                cursor.execute(
                    "INSERT INTO Scores (StudentName, Grade) VALUES (?, ?)",
                    (name, grade)
                )
                conn.commit()
            
            messagebox.showinfo("Успех", f"Оценка для студента {name} добавлена!")
            self.clear_fields()
            
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось добавить запись: {e}")
    
    def clear_fields(self):
        """Очищает поля ввода"""
        self.entry_name.delete(0, tk.END)
        self.entry_grade.delete(0, tk.END)
        self.entry_name.focus()


def main():
    """Главная функция для запуска приложения"""
    root = tk.Tk()
    app = TestScoresApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
