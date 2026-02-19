#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Демонстрация работы задания 143"""

import sqlite3

print("=" * 90)
print("ДЕМОНСТРАЦИЯ ЗАДАНИЯ 143: Поиск книг по году издания")
print("=" * 90)

# Демонстрация поиска для разных годов
years = [1900, 1930, 2000]

for year in years:
    print(f"\n{'=' * 90}")
    print(f"Книги, изданные ПОСЛЕ {year} года:")
    print("=" * 90)
    
    with sqlite3.connect("BookInfo.db") as conn:
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT Books.BookID, Books.Title, Authors.Name, Books.DatePublished
            FROM Books
            INNER JOIN Authors ON Books.AuthorID = Authors.AuthorID
            WHERE Books.DatePublished > ?
            ORDER BY Books.DatePublished
        """, (year,))
        
        records = cursor.fetchall()
        
        if records:
            print(f"{'ID':<5} {'Название':<45} {'Автор':<25} {'Год':<10}")
            print("-" * 85)
            for record in records:
                print(f"{record[0]:<5} {record[1]:<45} {record[2]:<25} {record[3]:<10}")
            print(f"\nВсего найдено: {len(records)} книг(и)")
        else:
            print(f"Книг, изданных после {year} года, не найдено.")

print("\n" + "=" * 90)
print("ЗАДАНИЕ 143 ВЫПОЛНЕНО УСПЕШНО!")
print("=" * 90)
