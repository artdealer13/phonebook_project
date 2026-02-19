#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Задача 144: Экспорт книг автора в текстовый файл
Позволяет пользователю ввести имя автора и сохраняет
все книги этого автора в текстовый файл с разделением дефисами.
"""

import sqlite3
import os


def export_author_books_to_file(author_name):
    """Экспортирует книги указанного автора в текстовый файл"""
    
    with sqlite3.connect("BookInfo.db") as conn:
        cursor = conn.cursor()
        
        # Поиск книг автора
        cursor.execute("""
            SELECT Books.BookID, Books.Title, Authors.Name, Books.DatePublished
            FROM Books
            INNER JOIN Authors ON Books.AuthorID = Authors.AuthorID
            WHERE Authors.Name = ?
            ORDER BY Books.BookID
        """, (author_name,))
        
        records = cursor.fetchall()
        
        if records:
            # Создание имени файла на основе имени автора
            filename = f"{author_name.replace(' ', '_')}_books.txt"
            
            # Запись в файл
            with open(filename, 'w', encoding='utf-8') as f:
                for record in records:
                    # Формат: ID - Title - Author - Year
                    line = f"{record[0]} - {record[1]} - {record[2]} - {record[3]}\n"
                    f.write(line)
            
            print(f"\nКниги автора {author_name} сохранены в файл: {filename}")
            print(f"Найдено книг: {len(records)}\n")
            
            # Отображение содержимого файла
            print("Содержимое файла:")
            print("=" * 80)
            with open(filename, 'r', encoding='utf-8') as f:
                print(f.read())
            print("=" * 80)
            
            return filename
        else:
            print(f"\nКниг автора {author_name} не найдено.\n")
            return None


def display_all_authors():
    """Отображает список всех авторов в базе данных"""
    
    with sqlite3.connect("BookInfo.db") as conn:
        cursor = conn.cursor()
        
        cursor.execute("SELECT Name FROM Authors ORDER BY Name")
        records = cursor.fetchall()
        
        if records:
            print("\nСписок авторов в базе данных:")
            print("-" * 40)
            for record in records:
                print(f"  • {record[0]}")
            print("-" * 40)
        else:
            print("\nАвторов в базе данных нет.\n")


if __name__ == "__main__":
    print("Программа экспорта книг автора в текстовый файл")
    print("=" * 60)
    
    # Отображение всех авторов
    display_all_authors()
    
    # Запрос имени автора
    author_name = input("\nВведите имя автора: ").strip()
    
    if author_name:
        export_author_books_to_file(author_name)
    else:
        print("Имя автора не указано.")
