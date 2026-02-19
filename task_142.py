#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Задача 142: Поиск книг по месту рождения автора
Выводит список авторов с местами рождения, затем позволяет найти книги
авторов, родившихся в указанном месте.
"""

import sqlite3


def display_authors_with_birthplace():
    """Отображает список авторов с местами рождения"""
    
    with sqlite3.connect("BookInfo.db") as conn:
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT Name, PlaceOfBirth
            FROM Authors
            ORDER BY Name
        """)
        
        records = cursor.fetchall()
        
        if records:
            print("\n" + "=" * 60)
            print(f"{'Автор':<30} {'Место рождения':<30}")
            print("=" * 60)
            
            for record in records:
                print(f"{record[0]:<30} {record[1]:<30}")
            
            print("=" * 60 + "\n")
        else:
            print("\nАвторов в базе данных нет.\n")


def find_books_by_birthplace(place):
    """Находит и отображает книги авторов, родившихся в указанном месте"""
    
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
            print(f"\nКниги авторов, родившихся в {place}:")
            print("=" * 80)
            print(f"{'Название':<45} {'Год издания':<15} {'Автор':<20}")
            print("=" * 80)
            
            for record in records:
                print(f"{record[0]:<45} {record[1]:<15} {record[2]:<20}")
            
            print("=" * 80 + "\n")
        else:
            print(f"\nКниг авторов, родившихся в {place}, не найдено.\n")


if __name__ == "__main__":
    print("Программа поиска книг по месту рождения автора")
    print("=" * 60)
    
    # Отображение всех авторов с местами рождения
    display_authors_with_birthplace()
    
    # Запрос места рождения
    place = input("Введите место рождения: ").strip()
    
    if place:
        find_books_by_birthplace(place)
    else:
        print("Место рождения не указано.")
