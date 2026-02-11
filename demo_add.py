#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Демонстрация добавления записи в PhoneBook"""

import sqlite3

print('=== ДЕМОНСТРАЦИЯ: Выбираем 2 - Добавить запись ===')
print()
print('Введите имя: John')
print('Введите фамилию: Anderson')
print('Введите номер телефона: 01234 567890')
print()

# Добавляем запись
with sqlite3.connect('PhoneBook.db') as conn:
    cursor = conn.cursor()
    cursor.execute(
        'INSERT INTO Names (FirstName, Surname, PhoneNumber) VALUES (?, ?, ?)',
        ('John', 'Anderson', '01234 567890')
    )
    conn.commit()
    print('Запись добавлена!')
    print()

# Показываем обновленный список
print('Обновленная телефонная книга:')
print('=' * 70)
print(f"{'ID':<5} {'Имя':<15} {'Фамилия':<15} {'Телефон':<20}")
print('=' * 70)

with sqlite3.connect('PhoneBook.db') as conn:
    cursor = conn.cursor()
    cursor.execute('SELECT ID, FirstName, Surname, PhoneNumber FROM Names')
    records = cursor.fetchall()
    for record in records:
        print(f"{record[0]:<5} {record[1]:<15} {record[2]:<15} {record[3]:<20}")

print('=' * 70)
