#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Задача 145 (Альтернативная версия): Консольное приложение для управления тестовыми оценками
Создает консольный интерфейс для ввода имен студентов и их оценок
с сохранением в базу данных SQL TestScores.
"""

import sqlite3
import os


class TestScoresConsoleApp:
    """Консольное приложение для управления тестовыми оценками студентов"""
    
    def __init__(self):
        """Инициализация приложения"""
        self.db_name = "TestScores.db"
        self.create_database()
    
    def create_database(self):
        """Создает базу данных TestScores"""
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS Scores (
                    ScoreID INTEGER PRIMARY KEY AUTOINCREMENT,
                    StudentName TEXT NOT NULL,
                    Grade TEXT NOT NULL
                )
            """)
            conn.commit()
    
    def clear_screen(self):
        """Очищает экран консоли"""
        os.system('clear' if os.name == 'posix' else 'cls')
    
    def display_header(self):
        """Отображает заголовок приложения"""
        print("\n" + "=" * 60)
        print(" " * 20 + "TestScores")
        print("=" * 60)
    
    def add_score(self):
        """Добавляет запись в базу данных"""
        self.clear_screen()
        self.display_header()
        
        print("\n" + "-" * 60)
        print("ДОБАВЛЕНИЕ НОВОЙ ЗАПИСИ")
        print("-" * 60)
        
        name = input("\nEnter student's name: ").strip()
        
        if not name:
            print("\n⚠️  Имя студента не может быть пустым!")
            input("\nНажмите Enter для продолжения...")
            return
        
        grade = input("Enter student's grade: ").strip()
        
        if not grade:
            print("\n⚠️  Оценка не может быть пустой!")
            input("\nНажмите Enter для продолжения...")
            return
        
        try:
            with sqlite3.connect(self.db_name) as conn:
                cursor = conn.cursor()
                cursor.execute(
                    "INSERT INTO Scores (StudentName, Grade) VALUES (?, ?)",
                    (name, grade)
                )
                conn.commit()
            
            print(f"\n✅ Оценка для студента '{name}' успешно добавлена!")
            
        except Exception as e:
            print(f"\n❌ Ошибка при добавлении записи: {e}")
        
        input("\nНажмите Enter для продолжения...")
    
    def view_all_scores(self):
        """Отображает все записи из базы данных"""
        self.clear_screen()
        self.display_header()
        
        print("\n" + "-" * 60)
        print("ВСЕ ЗАПИСИ В БАЗЕ ДАННЫХ")
        print("-" * 60)
        
        try:
            with sqlite3.connect(self.db_name) as conn:
                cursor = conn.cursor()
                cursor.execute("SELECT ScoreID, StudentName, Grade FROM Scores ORDER BY ScoreID")
                records = cursor.fetchall()
                
                if records:
                    print(f"\n{'ID':<5} {'Имя студента':<35} {'Оценка':<10}")
                    print("-" * 50)
                    for record in records:
                        print(f"{record[0]:<5} {record[1]:<35} {record[2]:<10}")
                    print("-" * 50)
                    print(f"Всего записей: {len(records)}")
                else:
                    print("\n📋 База данных пуста.")
        
        except Exception as e:
            print(f"\n❌ Ошибка при чтении базы данных: {e}")
        
        input("\nНажмите Enter для продолжения...")
    
    def clear_data(self):
        """Очищает все данные из базы"""
        self.clear_screen()
        self.display_header()
        
        print("\n" + "-" * 60)
        print("ОЧИСТКА БАЗЫ ДАННЫХ")
        print("-" * 60)
        
        confirm = input("\n⚠️  Вы уверены? Все данные будут удалены! (yes/no): ").strip().lower()
        
        if confirm in ['yes', 'y', 'да', 'д']:
            try:
                with sqlite3.connect(self.db_name) as conn:
                    cursor = conn.cursor()
                    cursor.execute("DELETE FROM Scores")
                    conn.commit()
                
                print("\n✅ Все записи успешно удалены!")
            
            except Exception as e:
                print(f"\n❌ Ошибка при удалении записей: {e}")
        else:
            print("\n❌ Операция отменена.")
        
        input("\nНажмите Enter для продолжения...")
    
    def show_menu(self):
        """Отображает главное меню"""
        self.clear_screen()
        self.display_header()
        
        print("\n┌─────────────────────────────────────────────────────────┐")
        print("│                      ГЛАВНОЕ МЕНЮ                       │")
        print("├─────────────────────────────────────────────────────────┤")
        print("│  1. Add     - Добавить новую запись                     │")
        print("│  2. View    - Просмотреть все записи                    │")
        print("│  3. Clear   - Очистить базу данных                      │")
        print("│  4. Exit    - Выход из программы                        │")
        print("└─────────────────────────────────────────────────────────┘")
    
    def run(self):
        """Запускает приложение"""
        while True:
            self.show_menu()
            
            choice = input("\nВыберите действие (1-4): ").strip()
            
            if choice == '1':
                self.add_score()
            elif choice == '2':
                self.view_all_scores()
            elif choice == '3':
                self.clear_data()
            elif choice == '4':
                self.clear_screen()
                print("\n" + "=" * 60)
                print(" " * 15 + "Спасибо за использование!")
                print(" " * 20 + "До свидания!")
                print("=" * 60 + "\n")
                break
            else:
                print("\n⚠️  Неверный выбор! Пожалуйста, выберите 1-4.")
                input("\nНажмите Enter для продолжения...")


def main():
    """Главная функция для запуска приложения"""
    app = TestScoresConsoleApp()
    app.run()


if __name__ == "__main__":
    main()
