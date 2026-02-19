#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Задача 143: Поиск книг по году издания
Позволяет пользователю ввести год и выводит все книги,
изданные после этого года, упорядоченные по году издания.
"""

import sqlite3


def find_books_after_year(year):
    """Находит и отображает книги, изданные после указанного года"""
    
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
            print(f"\nКниги, изданные после {year} года:")
            print("=" * 90)
            print(f"{'ID':<5} {'Название':<45} {'Автор':<25} {'Год издания':<10}")
            print("=" * 90)
            
            for record in records:
                print(f"{record[0]:<5} {record[1]:<45} {record[2]:<25} {record[3]:<10}")
            
            print("=" * 90 + "\n")
        else:
            print(f"\nКниг, изданных после {year} года, не найдено.\n")


if __name__ == "__main__":
    print("Программа поиска книг по году издания")
    print("=" * 60)
    
    try:
        year = int(input("\nВведите год: ").strip())
        find_books_after_year(year)
    except ValueError:
        print("Ошибка: необходимо ввести корректный год (число).")
    except Exception as e:
        print(f"Произошла ошибка: {e}")
