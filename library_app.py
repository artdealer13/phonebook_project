#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Приложение для управления библиотекой книг
Реализует полный CRUD функционал для работы с базой данных SQLite
"""

import sqlite3
import csv
from datetime import datetime


def create_database():
    """Создание базы данных и таблицы"""
    conn = sqlite3.connect('library.db')  # создаем или подключаемся к БД
    cursor = conn.cursor()
    
    # Создание таблицы books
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
    
    conn.commit()
    conn.close()
    print("База данных создана успешно!")


def add_book(title, author, year, genre, is_read=False):
    """Добавление новой книги в базу данных"""
    try:
        conn = sqlite3.connect('library.db')
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO books (title, author, year, genre, is_read)
            VALUES (?, ?, ?, ?, ?)
        ''', (title, author, year, genre, 1 if is_read else 0))
        
        conn.commit()
        conn.close()
        print(f"Книга '{title}' добавлена успешно!")
        return True
    except Exception as e:
        print(f"Ошибка при добавлении книги: {e}")
        return False


def get_all_books():
    """Получение всех книг из базы данных"""
    conn = sqlite3.connect('library.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM books')
    books = cursor.fetchall()
    conn.close()
    return books


def display_books(books):
    """Вывод списка книг в читаемом формате"""
    if not books:
        print("В библиотеке нет книг.")
        return
    
    print("\n" + "=" * 90)
    print("{:<5} {:<30} {:<20} {:<6} {:<15} {:<10}".format(
        "ID", "Название", "Автор", "Год", "Жанр", "Прочитана"
    ))
    print("=" * 90)
    
    for book in books:
        read_status = "Да" if book[5] == 1 else "Нет"
        print("{:<5} {:<30} {:<20} {:<6} {:<15} {:<10}".format(
            book[0], 
            book[1][:28] if len(book[1]) > 28 else book[1], 
            book[2][:18] if len(book[2]) > 18 else book[2], 
            book[3] if book[3] else "",
            book[4][:13] if book[4] and len(book[4]) > 13 else (book[4] if book[4] else ""), 
            read_status
        ))
    print("=" * 90)


def search_books(search_term, search_by="title"):
    """Поиск книг по различным критериям"""
    conn = sqlite3.connect('library.db')
    cursor = conn.cursor()
    
    if search_by == "title":
        cursor.execute('SELECT * FROM books WHERE title LIKE ?',
                      ('%' + search_term + '%',))
    elif search_by == "author":
        cursor.execute('SELECT * FROM books WHERE author LIKE ?',
                      ('%' + search_term + '%',))
    elif search_by == "genre":
        cursor.execute('SELECT * FROM books WHERE genre LIKE ?',
                      ('%' + search_term + '%',))
    
    books = cursor.fetchall()
    conn.close()
    return books


def update_book(book_id, **kwargs):
    """Обновление информации о книге"""
    if not kwargs:
        print("Не указаны поля для обновления!")
        return False
    
    try:
        conn = sqlite3.connect('library.db')
        cursor = conn.cursor()
        
        # Формируем SQL-запрос динамически
        set_clause = ", ".join([f"{key} = ?" for key in kwargs.keys()])
        sql = f"UPDATE books SET {set_clause} WHERE id = ?"
        
        # Подготавливаем значения
        values = list(kwargs.values())
        values.append(book_id)
        
        cursor.execute(sql, values)
        conn.commit()
        
        if cursor.rowcount > 0:
            print(f"Книга с ID {book_id} обновлена успешно!")
            result = True
        else:
            print(f"Книга с ID {book_id} не найдена!")
            result = False
        
        conn.close()
        return result
    except Exception as e:
        print(f"Ошибка при обновлении книги: {e}")
        return False


def delete_book(book_id):
    """Удаление книги из базы данных"""
    try:
        conn = sqlite3.connect('library.db')
        cursor = conn.cursor()
        
        cursor.execute('DELETE FROM books WHERE id = ?', (book_id,))
        conn.commit()
        
        if cursor.rowcount > 0:
            print(f"Книга с ID {book_id} удалена успешно!")
            result = True
        else:
            print(f"Книга с ID {book_id} не найдена!")
            result = False
        
        conn.close()
        return result
    except Exception as e:
        print(f"Ошибка при удалении книги: {e}")
        return False


def get_statistics():
    """Получение статистики по библиотеке"""
    conn = sqlite3.connect('library.db')
    cursor = conn.cursor()
    
    # Общее количество книг
    cursor.execute('SELECT COUNT(*) FROM books')
    total_books = cursor.fetchone()[0]
    
    # Количество прочитанных книг
    cursor.execute('SELECT COUNT(*) FROM books WHERE is_read = 1')
    read_books = cursor.fetchone()[0]
    
    # Количество непрочитанных книг
    unread_books = total_books - read_books
    
    # Количество книг по жанрам
    cursor.execute('SELECT genre, COUNT(*) FROM books GROUP BY genre')
    genre_stats = cursor.fetchall()
    
    conn.close()
    
    return {
        'total': total_books,
        'read': read_books,
        'unread': unread_books,
        'by_genre': genre_stats
    }


def display_statistics():
    """Отображение статистики"""
    stats = get_statistics()
    
    print("\n" + "=" * 50)
    print("СТАТИСТИКА БИБЛИОТЕКИ")
    print("=" * 50)
    print(f"Всего книг: {stats['total']}")
    print(f"Прочитанных: {stats['read']}")
    print(f"Непрочитанных: {stats['unread']}")
    
    if stats['by_genre']:
        print("\nРаспределение по жанрам:")
        for genre, count in stats['by_genre']:
            genre_name = genre if genre else "Без жанра"
            print(f"  {genre_name}: {count}")
    
    print("=" * 50)


def export_to_csv():
    """Экспорт данных в CSV-файл"""
    try:
        books = get_all_books()
        
        if not books:
            print("Нет данных для экспорта.")
            return False
        
        filename = f"library_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        
        with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
            writer = csv.writer(csvfile)
            
            # Заголовки
            writer.writerow(['ID', 'Название', 'Автор', 'Год', 'Жанр', 'Прочитана'])
            
            # Данные
            for book in books:
                read_status = "Да" if book[5] == 1 else "Нет"
                writer.writerow([book[0], book[1], book[2], book[3], book[4], read_status])
        
        print(f"Данные успешно экспортированы в файл: {filename}")
        return True
    except Exception as e:
        print(f"Ошибка при экспорте данных: {e}")
        return False


def validate_year(year_str):
    """Валидация года издания"""
    try:
        year = int(year_str)
        current_year = datetime.now().year
        if 1000 <= year <= current_year:
            return year
        else:
            print(f"Год должен быть от 1000 до {current_year}")
            return None
    except ValueError:
        print("Год должен быть числом!")
        return None


def add_sample_books():
    """Добавление примеров книг в базу данных"""
    sample_books = [
        ("Война и мир", "Лев Толстой", 1869, "Роман", False),
        ("Мастер и Маргарита", "Михаил Булгаков", 1967, "Роман", True),
        ("Преступление и наказание", "Федор Достоевский", 1866, "Роман", True),
        ("Евгений Онегин", "Александр Пушкин", 1833, "Роман в стихах", False),
        ("Анна Каренина", "Лев Толстой", 1877, "Роман", True)
    ]
    
    for book in sample_books:
        add_book(*book)
    
    print("\nДобавлено 5 примеров книг в библиотеку!")


def main_menu():
    """Главное меню приложения"""
    while True:
        print("\n" + "=" * 50)
        print("БИБЛИОТЕКА КНИГ - ГЛАВНОЕ МЕНЮ")
        print("=" * 50)
        print("1. Показать все книги")
        print("2. Добавить новую книгу")
        print("3. Поиск книги")
        print("4. Обновить информацию о книге")
        print("5. Удалить книгу")
        print("6. Статистика")
        print("7. Экспорт в CSV")
        print("8. Добавить примеры книг")
        print("9. Выход")
        
        choice = input("\nВыберите действие (1-9): ")
        
        if choice == "1":
            books = get_all_books()
            display_books(books)
        
        elif choice == "2":
            print("\nДОБАВЛЕНИЕ НОВОЙ КНИГИ")
            title = input("Название книги: ").strip()
            if not title:
                print("Название не может быть пустым!")
                continue
            
            author = input("Автор: ").strip()
            if not author:
                print("Автор не может быть пустым!")
                continue
            
            year_str = input("Год издания: ").strip()
            year = validate_year(year_str) if year_str else None
            if year_str and year is None:
                continue
            
            genre = input("Жанр: ").strip()
            is_read_input = input("Прочитана? (да/нет): ").strip().lower()
            is_read = is_read_input == "да"
            
            add_book(title, author, year, genre, is_read)
        
        elif choice == "3":
            print("\nПОИСК КНИГИ")
            print("1. По названию")
            print("2. По автору")
            print("3. По жанру")
            
            search_choice = input("Выберите критерий поиска (1-3): ")
            
            if search_choice == "1":
                search_by = "title"
            elif search_choice == "2":
                search_by = "author"
            elif search_choice == "3":
                search_by = "genre"
            else:
                print("Неверный выбор!")
                continue
            
            search_term = input("Введите поисковый запрос: ").strip()
            if not search_term:
                print("Поисковый запрос не может быть пустым!")
                continue
            
            found_books = search_books(search_term, search_by)
            display_books(found_books)
        
        elif choice == "4":
            print("\nОБНОВЛЕНИЕ ИНФОРМАЦИИ О КНИГЕ")
            
            try:
                book_id = int(input("Введите ID книги: "))
            except ValueError:
                print("ID должен быть числом!")
                continue
            
            print("Введите новые значения (оставьте пустым, чтобы не менять):")
            title = input("Название книги: ").strip()
            author = input("Автор: ").strip()
            year_str = input("Год издания: ").strip()
            genre = input("Жанр: ").strip()
            is_read = input("Прочитана? (да/нет): ").strip()
            
            update_data = {}
            if title:
                update_data['title'] = title
            if author:
                update_data['author'] = author
            if year_str:
                year = validate_year(year_str)
                if year:
                    update_data['year'] = year
                else:
                    continue
            if genre:
                update_data['genre'] = genre
            if is_read:
                update_data['is_read'] = 1 if is_read.lower() == "да" else 0
            
            update_book(book_id, **update_data)
        
        elif choice == "5":
            print("\nУДАЛЕНИЕ КНИГИ")
            
            try:
                book_id = int(input("Введите ID книги для удаления: "))
            except ValueError:
                print("ID должен быть числом!")
                continue
            
            confirm = input(f"Вы уверены, что хотите удалить книгу с ID {book_id}? (да/нет): ")
            if confirm.lower() == "да":
                delete_book(book_id)
        
        elif choice == "6":
            display_statistics()
        
        elif choice == "7":
            export_to_csv()
        
        elif choice == "8":
            confirm = input("Добавить 5 примеров книг в библиотеку? (да/нет): ")
            if confirm.lower() == "да":
                add_sample_books()
        
        elif choice == "9":
            print("Выход из программы...")
            break
        
        else:
            print("Неверный выбор! Попробуйте снова.")
        
        input("\nНажмите Enter для продолжения...")


# Запуск приложения
if __name__ == "__main__":
    create_database()  # создаем БД при запуске
    main_menu()
