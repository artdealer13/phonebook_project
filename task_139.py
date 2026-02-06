#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Задача 139: Создание базы данных PhoneBook
Создает базу данных SQLite с таблицей контактов
"""

import sqlite3


def create_phonebook_database():
    """Создает базу данных PhoneBook с таблицей Names и начальными данными"""
    
    # Подключение к базе данных (создается автоматически, если не существует)
    with sqlite3.connect("PhoneBook.db") as conn:
        cursor = conn.cursor()
        
        # Удаление таблицы, если она существует (для повторного запуска)
        cursor.execute("DROP TABLE IF EXISTS Names")
        
        # Создание таблицы Names
        cursor.execute("""
            CREATE TABLE Names (
                ID INTEGER PRIMARY KEY AUTOINCREMENT,
                FirstName TEXT,
                Surname TEXT,
                PhoneNumber TEXT
            )
        """)
        
        # Данные для вставки
        records = [
            ("Simon", "Howes", "01223 349752"),
            ("Karen", "Phillips", "01954 295773"),
            ("Darren", "Smith", "01583 749012"),
            ("Anne", "Jones", "01323 567322"),
            ("Mark", "Smith", "01223 855534")
        ]
        
        # Вставка записей с использованием параметризованных запросов
        cursor.executemany(
            "INSERT INTO Names (FirstName, Surname, PhoneNumber) VALUES (?, ?, ?)",
            records
        )
        
        # Фиксация изменений
        conn.commit()
        
        print("База данных PhoneBook создана успешно!")


if __name__ == "__main__":
    create_phonebook_database()
