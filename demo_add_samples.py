#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Демонстрация добавления примеров книг"""

import sqlite3

print("=== ДЕМОНСТРАЦИЯ: Выбираем 8 - Добавить примеры книг ===")
print()
print("Добавить 5 примеров книг в библиотеку? (да/нет): да")
print()

# Создаем БД если её нет
conn = sqlite3.connect('library.db')
cursor = conn.cursor()
cursor.execute('''
    CREATE TABLE IF NOT EXISTS books (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        author TEXT NOT NULL,
        year INTEGER,
        genre TEXT,
        is_read INTEGER DEFAULT 0
    )
''')

# Очищаем таблицу для демо
cursor.execute('DELETE FROM books')

sample_books = [
    ("Война и мир", "Лев Толстой", 1869, "Роман", 0),
    ("Мастер и Маргарита", "Михаил Булгаков", 1967, "Роман", 1),
    ("Преступление и наказание", "Федор Достоевский", 1866, "Роман", 1),
    ("Евгений Онегин", "Александр Пушкин", 1833, "Роман в стихах", 0),
    ("Анна Каренина", "Лев Толстой", 1877, "Роман", 1)
]

for book in sample_books:
    cursor.execute('''
        INSERT INTO books (title, author, year, genre, is_read)
        VALUES (?, ?, ?, ?, ?)
    ''', book)
    print(f"Книга '{book[0]}' добавлена успешно!")

conn.commit()
conn.close()

print("\nДобавлено 5 примеров книг в библиотеку!")
