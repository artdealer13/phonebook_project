#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Демонстрация работы задания 142"""

import sqlite3

print("=" * 70)
print("ДЕМОНСТРАЦИЯ ЗАДАНИЯ 142: Поиск книг по месту рождения автора")
print("=" * 70)

# Отображение всех авторов с местами рождения
with sqlite3.connect("BookInfo.db") as conn:
    cursor = conn.cursor()
    
    cursor.execute("SELECT Name, PlaceOfBirth FROM Authors ORDER BY Name")
    records = cursor.fetchall()
    
    print("\nСписок авторов с местами рождения:")
    print("=" * 60)
    print(f"{'Автор':<30} {'Место рождения':<30}")
    print("=" * 60)
    
    for record in records:
        print(f"{record[0]:<30} {record[1]:<30}")
    
    print("=" * 60)

# Демонстрация поиска для разных мест
places = ["Torquay", "Dublin", "Bristol"]

for place in places:
    print(f"\n{'=' * 70}")
    print(f"Поиск книг авторов, родившихся в: {place}")
    print("=" * 70)
    
    with sqlite3.connect("BookInfo.db") as conn:
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT Books.Title, Books.DatePublished, Authors.Name
            FROM Books
            INNER JOIN Authors ON Books.AuthorID = Authors.AuthorID
            WHERE Authors.PlaceOfBirth = ?
            ORDER BY Books.DatePublished
        """, (place,))
        
        records = cursor.fetchall()
        
        if records:
            print(f"{'Название':<45} {'Год':<10} {'Автор':<20}")
            print("-" * 75)
            for record in records:
                print(f"{record[0]:<45} {record[1]:<10} {record[2]:<20}")
        else:
            print(f"Книг не найдено.")

print("\n" + "=" * 70)
print("ЗАДАНИЕ 142 ВЫПОЛНЕНО УСПЕШНО!")
print("=" * 70)
