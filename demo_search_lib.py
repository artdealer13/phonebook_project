#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Демонстрация поиска книг"""

import sqlite3

print("=== ДЕМОНСТРАЦИЯ: Выбираем 3 - Поиск книги ===")
print()
print("ПОИСК КНИГИ")
print("1. По названию")
print("2. По автору")
print("3. По жанру")
print()
print("Выберите критерий поиска (1-3): 2")
print()
print("Введите поисковый запрос: Толстой")
print()

conn = sqlite3.connect('library.db')
cursor = conn.cursor()
cursor.execute('SELECT * FROM books WHERE author LIKE ?', ('%Толстой%',))
books = cursor.fetchall()
conn.close()

if books:
    print("\n" + "=" * 100)
    print("{:<5} {:<30} {:<25} {:<6} {:<15} {:<10}".format(
        "ID", "Название", "Автор", "Год", "Жанр", "Прочитана"
    ))
    print("=" * 100)
    
    for book in books:
        read_status = "Да" if book[5] == 1 else "Нет"
        title = book[1][:28] if len(book[1]) > 28 else book[1]
        author = book[2][:23] if len(book[2]) > 23 else book[2]
        genre = (book[4][:13] if book[4] and len(book[4]) > 13 else book[4]) if book[4] else ""
        
        print("{:<5} {:<30} {:<25} {:<6} {:<15} {:<10}".format(
            book[0], title, author, book[3], genre, read_status
        ))
    
    print("=" * 100)
    print(f"\nНайдено книг: {len(books)}")
else:
    print("Книги не найдены")
