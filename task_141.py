#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Задача 141: Создание базы данных BookInfo
Создает базу данных с таблицами Authors и Books со связью FOREIGN KEY
"""

import sqlite3


def create_bookinfo_database():
    """Создает базу данных BookInfo с таблицами Authors и Books"""
    
    # Подключение к базе данных
    with sqlite3.connect("BookInfo.db") as conn:
        cursor = conn.cursor()
        
        # Удаление таблиц, если они существуют (для повторного запуска)
        cursor.execute("DROP TABLE IF EXISTS Books")
        cursor.execute("DROP TABLE IF EXISTS Authors")
        
        # Создание таблицы Authors
        cursor.execute("""
            CREATE TABLE Authors (
                AuthorID INTEGER PRIMARY KEY AUTOINCREMENT,
                Name TEXT,
                PlaceOfBirth TEXT
            )
        """)
        
        # Вставка данных об авторах
        authors = [
            ("Agatha Christie", "Torquay"),
            ("Cecelia Ahern", "Dublin"),
            ("J. K. Rowling", "Bristol"),
            ("Oscar Wilde", "Dublin")
        ]
        
        cursor.executemany(
            "INSERT INTO Authors (Name, PlaceOfBirth) VALUES (?, ?)",
            authors
        )
        
        # Создание таблицы Books с внешним ключом
        cursor.execute("""
            CREATE TABLE Books (
                BookID INTEGER PRIMARY KEY AUTOINCREMENT,
                Title TEXT,
                AuthorID INTEGER,
                DatePublished INTEGER,
                FOREIGN KEY (AuthorID) REFERENCES Authors(AuthorID)
            )
        """)
        
        # Получение ID авторов для вставки книг
        cursor.execute("SELECT AuthorID, Name FROM Authors WHERE Name = ?", ("Oscar Wilde",))
        oscar_wilde_id = cursor.fetchone()[0]
        
        cursor.execute("SELECT AuthorID, Name FROM Authors WHERE Name = ?", ("J. K. Rowling",))
        jk_rowling_id = cursor.fetchone()[0]
        
        # Вставка данных о книгах
        books = [
            ("De Profundis", oscar_wilde_id, 1905),
            ("Harry Potter and the Chamber of Secrets", jk_rowling_id, 1998)
        ]
        
        cursor.executemany(
            "INSERT INTO Books (Title, AuthorID, DatePublished) VALUES (?, ?, ?)",
            books
        )
        
        # Фиксация изменений
        conn.commit()
        
        print("База данных BookInfo создана успешно!")


def display_all_books():
    """Отображает все книги с именами авторов используя JOIN"""
    
    with sqlite3.connect("BookInfo.db") as conn:
        cursor = conn.cursor()
        
        # Запрос с JOIN для получения информации о книгах и авторах
        cursor.execute("""
            SELECT Books.BookID, Books.Title, Authors.Name, Books.DatePublished
            FROM Books
            INNER JOIN Authors ON Books.AuthorID = Authors.AuthorID
            ORDER BY Books.BookID
        """)
        
        records = cursor.fetchall()
        
        if records:
            # Печать заголовка таблицы
            print("\n" + "=" * 90)
            print(f"{'ID':<5} {'Название':<45} {'Автор':<25} {'Год издания':<10}")
            print("=" * 90)
            
            # Печать данных о книгах
            for record in records:
                print(f"{record[0]:<5} {record[1]:<45} {record[2]:<25} {record[3]:<10}")
            
            print("=" * 90 + "\n")
        else:
            print("\nКниг в базе данных нет.\n")


if __name__ == "__main__":
    create_bookinfo_database()
    
    # Отображение всех книг с авторами
    print("\nСписок книг в базе данных:")
    display_all_books()
