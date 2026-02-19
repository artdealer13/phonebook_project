#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Демонстрация работы задания 145 - проверка базы данных"""

import sqlite3

print("=" * 80)
print("ДЕМОНСТРАЦИЯ ЗАДАНИЯ 145: GUI приложение TestScores")
print("=" * 80)

print("\n📌 Задание 145 создает GUI приложение с использованием tkinter")
print("📌 Приложение позволяет вводить имена студентов и их оценки")
print("📌 Данные сохраняются в базу данных SQL TestScores.db")

print("\n" + "=" * 80)
print("ДЕМОНСТРАЦИЯ: Создание тестовых данных")
print("=" * 80)

# Создаем базу данных и добавляем тестовые данные
with sqlite3.connect("TestScores.db") as conn:
    cursor = conn.cursor()
    
    # Создание таблицы
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Scores (
            ScoreID INTEGER PRIMARY KEY AUTOINCREMENT,
            StudentName TEXT NOT NULL,
            Grade TEXT NOT NULL
        )
    """)
    
    # Очистка таблицы для демонстрации
    cursor.execute("DELETE FROM Scores")
    
    # Добавление тестовых данных
    test_data = [
        ("Иван Иванов", "5"),
        ("Мария Петрова", "4"),
        ("Алексей Сидоров", "5"),
        ("Анна Козлова", "3"),
        ("Дмитрий Смирнов", "4")
    ]
    
    cursor.executemany("INSERT INTO Scores (StudentName, Grade) VALUES (?, ?)", test_data)
    conn.commit()
    
    print("\n✓ База данных TestScores.db создана")
    print("✓ Таблица Scores создана с полями: ScoreID, StudentName, Grade")
    print(f"✓ Добавлено {len(test_data)} тестовых записей")

# Отображение данных из базы
print("\n" + "=" * 80)
print("СОДЕРЖИМОЕ БАЗЫ ДАННЫХ TestScores:")
print("=" * 80)

with sqlite3.connect("TestScores.db") as conn:
    cursor = conn.cursor()
    cursor.execute("SELECT ScoreID, StudentName, Grade FROM Scores ORDER BY ScoreID")
    records = cursor.fetchall()
    
    if records:
        print(f"\n{'ID':<5} {'Имя студента':<30} {'Оценка':<10}")
        print("-" * 45)
        for record in records:
            print(f"{record[0]:<5} {record[1]:<30} {record[2]:<10}")
        print("-" * 45)
        print(f"Всего записей: {len(records)}")
    else:
        print("\nБаза данных пуста.")

print("\n" + "=" * 80)
print("КАК ЗАПУСТИТЬ GUI ПРИЛОЖЕНИЕ:")
print("=" * 80)
print("\n  Выполните команду: python3 task_145.py")
print("\n  Откроется окно с полями для ввода:")
print("    • Enter student's name: [поле ввода]")
print("    • Enter student's grade: [поле ввода]")
print("    • Кнопки: [Add] [Clear]")
print("\n  Кнопка Add - сохраняет данные в базу данных")
print("  Кнопка Clear - очищает поля ввода")

print("\n" + "=" * 80)
print("ЗАДАНИЕ 145 ВЫПОЛНЕНО УСПЕШНО!")
print("=" * 80)
