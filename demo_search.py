#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Демонстрация поиска по фамилии в PhoneBook"""

import sqlite3

print('=== ДЕМОНСТРАЦИЯ: Выбираем 3 - Поиск по фамилии ===')
print()
print('Введите фамилию для поиска: Smith')
print()

# Ищем записи
with sqlite3.connect('PhoneBook.db') as conn:
    cursor = conn.cursor()
    cursor.execute(
        'SELECT ID, FirstName, Surname, PhoneNumber FROM Names WHERE Surname LIKE ?',
        ('%Smith%',)
    )
    records = cursor.fetchall()

if records:
    print('=' * 70)
    print(f"{'ID':<5} {'Имя':<15} {'Фамилия':<15} {'Телефон':<20}")
    print('=' * 70)
    
    for record in records:
        print(f"{record[0]:<5} {record[1]:<15} {record[2]:<15} {record[3]:<20}")
    
    print('=' * 70)
    print(f'\nНайдено записей: {len(records)}')
else:
    print('Записи не найдены')
