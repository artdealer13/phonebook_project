#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Простой запуск веб-сервера для задания 145"""

import subprocess
import sys
import time
import webbrowser

print("\n" + "=" * 60)
print(" " * 15 + "TestScores Web Application")
print("=" * 60)
print("\n🚀 Запуск веб-сервера...")

# Запуск сервера
process = subprocess.Popen(
    [sys.executable, 'task_145_web.py'],
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    text=True
)

# Ждем, пока сервер запустится
time.sleep(2)

# Проверяем, что процесс запущен
if process.poll() is None:
    print("✅ Сервер успешно запущен!")
    print("\n📍 Адрес: http://localhost:8080")
    print("\n💡 Открываю браузер...")
    
    time.sleep(1)
    
    # Открываем браузер
    try:
        webbrowser.open('http://localhost:8080')
        print("✅ Браузер открыт!")
    except Exception as e:
        print(f"⚠️  Не удалось открыть браузер автоматически: {e}")
        print("\n👉 Откройте браузер вручную и перейдите на:")
        print("   http://localhost:8080")
    
    print("\n" + "=" * 60)
    print("📌 Сервер работает. Нажмите Ctrl+C для остановки.")
    print("=" * 60)
    
    try:
        # Ждем завершения
        process.wait()
    except KeyboardInterrupt:
        print("\n\n🛑 Остановка сервера...")
        process.terminate()
        process.wait()
        print("✅ Сервер остановлен\n")
else:
    print("❌ Ошибка при запуске сервера!")
    stderr = process.stderr.read()
    if stderr:
        print(f"Ошибка: {stderr}")
