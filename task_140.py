#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Задача 140: Приложение для управления телефонной книгой
Интерактивное меню для работы с базой данных PhoneBook
"""

import sqlite3


def display_all_records():
    """Отображает все записи из телефонной книги"""
    with sqlite3.connect("PhoneBook.db") as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT ID, FirstName, Surname, PhoneNumber FROM Names")
        records = cursor.fetchall()
        
        if records:
            # Печать заголовка таблицы
            print("\n" + "=" * 70)
            print(f"{'ID':<5} {'Имя':<15} {'Фамилия':<15} {'Телефон':<20}")
            print("=" * 70)
            
            # Печать данных
            for record in records:
                print(f"{record[0]:<5} {record[1]:<15} {record[2]:<15} {record[3]:<20}")
            
            print("=" * 70 + "\n")
        else:
            print("\nТелефонная книга пуста.\n")


def add_record():
    """Добавляет новую запись в телефонную книгу"""
    first_name = input("Введите имя: ")
    surname = input("Введите фамилию: ")
    phone_number = input("Введите номер телефона: ")
    
    with sqlite3.connect("PhoneBook.db") as conn:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO Names (FirstName, Surname, PhoneNumber) VALUES (?, ?, ?)",
            (first_name, surname, phone_number)
        )
        conn.commit()
        print("Запись добавлена!\n")


def search_by_surname():
    """Поиск записей по фамилии"""
    surname = input("Введите фамилию для поиска: ")
    
    with sqlite3.connect("PhoneBook.db") as conn:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT ID, FirstName, Surname, PhoneNumber FROM Names WHERE Surname LIKE ?",
            (f"%{surname}%",)
        )
        records = cursor.fetchall()
        
        if records:
            # Печать заголовка таблицы
            print("\n" + "=" * 70)
            print(f"{'ID':<5} {'Имя':<15} {'Фамилия':<15} {'Телефон':<20}")
            print("=" * 70)
            
            # Печать найденных записей
            for record in records:
                print(f"{record[0]:<5} {record[1]:<15} {record[2]:<15} {record[3]:<20}")
            
            print("=" * 70 + "\n")
        else:
            print("Записи не найдены\n")


def delete_record():
    """Удаляет запись по ID"""
    # Сначала показываем все записи
    display_all_records()
    
    try:
        record_id = int(input("Введите ID для удаления: "))
        
        with sqlite3.connect("PhoneBook.db") as conn:
            cursor = conn.cursor()
            
            # Проверка существования записи
            cursor.execute("SELECT ID FROM Names WHERE ID = ?", (record_id,))
            if cursor.fetchone():
                cursor.execute("DELETE FROM Names WHERE ID = ?", (record_id,))
                conn.commit()
                print("Запись удалена!\n")
            else:
                print("Запись с таким ID не найдена.\n")
    
    except ValueError:
        print("Ошибка: введите числовое значение ID.\n")


def display_menu():
    """Отображает главное меню"""
    print("Главное меню")
    print()
    print("1) Просмотреть телефонную книгу")
    print("2) Добавить запись")
    print("3) Поиск по фамилии")
    print("4) Удалить запись")
    print("5) Выход")
    print()


def main():
    """Основная функция программы"""
    while True:
        display_menu()
        choice = input("Введите ваш выбор: ")
        
        if choice == "1":
            display_all_records()
        elif choice == "2":
            add_record()
        elif choice == "3":
            search_by_surname()
        elif choice == "4":
            delete_record()
        elif choice == "5":
            print("До свидания!")
            break
        else:
            print("Неверный выбор. Попробуйте снова.\n")


if __name__ == "__main__":
    main()
