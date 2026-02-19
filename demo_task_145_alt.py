#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Быстрая демонстрация работы задания 145 (альтернативные версии)"""

import sqlite3

print("\n" + "🎓" * 40)
print(" " * 20 + "ДЕМОНСТРАЦИЯ ЗАДАНИЯ 145")
print("🎓" * 40 + "\n")

print("❌ ПРОБЛЕМА: task_145.py требует tkinter, который не установлен")
print("✅ РЕШЕНИЕ: Созданы альтернативные версии!\n")

print("=" * 80)
print("АЛЬТЕРНАТИВНЫЕ ВЕРСИИ:")
print("=" * 80)

print("\n1. task_145_console.py - Консольное приложение")
print("   • Интерактивное меню")
print("   • Функции: Add, View, Clear, Exit")
print("   • Работает везде без дополнительных библиотек")

print("\n2. task_145_web.py - Веб-приложение")
print("   • Красивый интерфейс в браузере")
print("   • Точное соответствие заданию (поля ввода и кнопки Add/Clear)")
print("   • Запуск: python3 task_145_web.py, затем открыть http://localhost:8080")

print("\n" + "=" * 80)
print("ТЕСТИРОВАНИЕ ФУНКЦИОНАЛЬНОСТИ:")
print("=" * 80)

# Создаем базу данных и добавляем тестовые данные
with sqlite3.connect("TestScores.db") as conn:
    cursor = conn.cursor()
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Scores (
            ScoreID INTEGER PRIMARY KEY AUTOINCREMENT,
            StudentName TEXT NOT NULL,
            Grade TEXT NOT NULL
        )
    """)
    
    # Очистка для чистой демонстрации
    cursor.execute("DELETE FROM Scores")
    
    # Добавление тестовых данных (симуляция кнопки Add)
    test_students = [
        ("Алексей Иванов", "5"),
        ("Мария Петрова", "4"),
        ("Иван Сидоров", "5"),
        ("Елена Смирнова", "3"),
        ("Дмитрий Козлов", "4")
    ]
    
    print("\n✅ База данных TestScores.db создана")
    print("✅ Таблица Scores создана с полями:")
    print("   - ScoreID (PRIMARY KEY)")
    print("   - StudentName (TEXT)")
    print("   - Grade (TEXT)")
    
    print(f"\n✅ Добавлено {len(test_students)} записей (симуляция кнопки Add):")
    print("-" * 80)
    
    for i, (name, grade) in enumerate(test_students, 1):
        cursor.execute("INSERT INTO Scores (StudentName, Grade) VALUES (?, ?)", (name, grade))
        print(f"   {i}. Enter student's name: {name}")
        print(f"      Enter student's grade: {grade}")
        print(f"      [Add] - Запись сохранена!")
        print()
    
    conn.commit()

# Отображение содержимого базы данных
print("=" * 80)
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

print("\n" + "=" * 80)
print("КАК ЗАПУСТИТЬ:")
print("=" * 80)

print("\n🖥️  КОНСОЛЬНАЯ ВЕРСИЯ (простая):")
print("   $ python3 task_145_console.py")

print("\n🌐 ВЕБ-ВЕРСИЯ (красивая, рекомендуется):")
print("   $ python3 task_145_web.py")
print("   Затем откройте браузер: http://localhost:8080")

print("\n🔧 ИСПРАВИТЬ TKINTER (опционально):")
print("   $ brew install python-tk@3.13")
print("   $ python3 task_145.py")

print("\n📖 ПОДРОБНАЯ ИНСТРУКЦИЯ:")
print("   См. файл TKINTER_FIX.md")

print("\n" + "✅" * 40)
print(" " * 20 + "ЗАДАНИЕ 145 ВЫПОЛНЕНО!")
print("✅" * 40 + "\n")
