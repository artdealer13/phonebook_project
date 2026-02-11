#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Демонстрация статистики библиотеки"""

import sqlite3

print("=== ДЕМОНСТРАЦИЯ: Выбираем 6 - Статистика ===")
print()

conn = sqlite3.connect('library.db')
cursor = conn.cursor()

# Общая статистика
cursor.execute('SELECT COUNT(*) FROM books')
total = cursor.fetchone()[0]

cursor.execute('SELECT COUNT(*) FROM books WHERE is_read = 1')
read = cursor.fetchone()[0]

cursor.execute('SELECT COUNT(*) FROM books WHERE is_read = 0')
unread = cursor.fetchone()[0]

# Статистика по жанрам
cursor.execute('''
    SELECT genre, COUNT(*) as count 
    FROM books 
    GROUP BY genre 
    ORDER BY count DESC
''')
by_genre = cursor.fetchall()

conn.close()

print("\n" + "=" * 50)
print("СТАТИСТИКА БИБЛИОТЕКИ")
print("=" * 50)
print(f"Всего книг: {total}")
print(f"Прочитанных: {read}")
print(f"Непрочитанных: {unread}")

if by_genre:
    print("\nРаспределение по жанрам:")
    for genre, count in by_genre:
        genre_name = genre if genre else "Без жанра"
        print(f"  {genre_name}: {count}")

print("=" * 50)
