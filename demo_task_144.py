#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Демонстрация работы задания 144"""

import sqlite3
import os

print("=" * 80)
print("ДЕМОНСТРАЦИЯ ЗАДАНИЯ 144: Экспорт книг автора в текстовый файл")
print("=" * 80)

# Получаем список всех авторов
with sqlite3.connect("BookInfo.db") as conn:
    cursor = conn.cursor()
    cursor.execute("SELECT Name FROM Authors ORDER BY Name")
    authors = [row[0] for row in cursor.fetchall()]

print("\nСписок авторов в базе данных:")
print("-" * 40)
for author in authors:
    print(f"  • {author}")
print("-" * 40)

# Демонстрация экспорта для Агаты Кристи
author_name = "Agatha Christie"
print(f"\n{'=' * 80}")
print(f"Экспорт книг автора: {author_name}")
print("=" * 80)

with sqlite3.connect("BookInfo.db") as conn:
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT Books.BookID, Books.Title, Authors.Name, Books.DatePublished
        FROM Books
        INNER JOIN Authors ON Books.AuthorID = Authors.AuthorID
        WHERE Authors.Name = ?
        ORDER BY Books.BookID
    """, (author_name,))
    
    records = cursor.fetchall()
    
    if records:
        filename = f"{author_name.replace(' ', '_')}_books.txt"
        
        with open(filename, 'w', encoding='utf-8') as f:
            for record in records:
                line = f"{record[0]} - {record[1]} - {record[2]} - {record[3]}\n"
                f.write(line)
        
        print(f"\n✓ Книги сохранены в файл: {filename}")
        print(f"✓ Найдено книг: {len(records)}")
        
        print("\nСодержимое файла:")
        print("-" * 80)
        with open(filename, 'r', encoding='utf-8') as f:
            print(f.read())
        print("-" * 80)
    else:
        print(f"\nКниг автора {author_name} не найдено.")

print("\n" + "=" * 80)
print("ЗАДАНИЕ 144 ВЫПОЛНЕНО УСПЕШНО!")
print("=" * 80)
