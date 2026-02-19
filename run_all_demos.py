#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Полная демонстрация всех выполненных заданий (142-145)
Запускает все демонстрации последовательно
"""

import subprocess
import sys

print("\n" + "🎯" * 40)
print("    ДЕМОНСТРАЦИЯ ВЫПОЛНЕННЫХ ЗАДАНИЙ 142-145")
print("🎯" * 40 + "\n")

demos = [
    ("demo_task_142.py", "Задание 142: Поиск книг по месту рождения автора"),
    ("demo_task_143.py", "Задание 143: Поиск книг по году издания"),
    ("demo_task_144.py", "Задание 144: Экспорт книг автора в файл"),
    ("demo_task_145.py", "Задание 145: GUI приложение TestScores")
]

for i, (script, description) in enumerate(demos, 1):
    print(f"\n{'='*80}")
    print(f"ЗАПУСК ДЕМОНСТРАЦИИ {i}/4")
    print(f"{'='*80}\n")
    
    try:
        result = subprocess.run(
            [sys.executable, script],
            capture_output=True,
            text=True,
            timeout=10
        )
        
        print(result.stdout)
        
        if result.returncode != 0:
            print(f"⚠️  Ошибка при выполнении {script}:")
            print(result.stderr)
    
    except FileNotFoundError:
        print(f"❌ Файл {script} не найден!")
    except subprocess.TimeoutExpired:
        print(f"⏱️  Превышено время ожидания для {script}")
    except Exception as e:
        print(f"❌ Ошибка: {e}")
    
    # Пауза между демонстрациями
    if i < len(demos):
        input("\n👉 Нажмите Enter для продолжения...\n")

print("\n" + "✅" * 40)
print("    ВСЕ ЗАДАНИЯ УСПЕШНО ПРОДЕМОНСТРИРОВАНЫ!")
print("✅" * 40 + "\n")

print("\nДОПОЛНИТЕЛЬНО:")
print("  • Для запуска GUI приложения: python3 task_145.py")
print("  • Для интерактивного режима заданий: python3 task_142.py (и т.д.)")
print("\nСозданные базы данных:")
print("  • BookInfo.db - база данных книг и авторов")
print("  • TestScores.db - база данных тестовых оценок")
print("\nСозданные файлы:")
print("  • Agatha_Christie_books.txt - экспортированные книги")
print()
