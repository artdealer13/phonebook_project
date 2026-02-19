#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Добавление дополнительных книг в базу данных для демонстрации"""

import sqlite3

with sqlite3.connect('BookInfo.db') as conn:
    cursor = conn.cursor()
    
    # Получаем ID авторов
    cursor.execute('SELECT AuthorID FROM Authors WHERE Name = ?', ('Agatha Christie',))
    result = cursor.fetchone()
    if result:
        agatha_id = result[0]
        
        # Добавляем книги Агаты Кристи
        books_agatha = [
            ('Murder on the Orient Express', agatha_id, 1934),
            ('The murder on the links', agatha_id, 1923),
            ('The secret adversary', agatha_id, 1921),
            ('The seven dials mystery', agatha_id, 1929)
        ]
        
        for book in books_agatha:
            cursor.execute('INSERT INTO Books (Title, AuthorID, DatePublished) VALUES (?, ?, ?)', book)
    
    cursor.execute('SELECT AuthorID FROM Authors WHERE Name = ?', ('Cecelia Ahern',))
    result = cursor.fetchone()
    if result:
        cecelia_id = result[0]
        
        # Добавляем книги Сеселии Ахерн
        books_cecelia = [
            ('PS, I Love You', cecelia_id, 2004),
            ('Love, Rosie', cecelia_id, 2004)
        ]
        
        for book in books_cecelia:
            cursor.execute('INSERT INTO Books (Title, AuthorID, DatePublished) VALUES (?, ?, ?)', book)
    
    conn.commit()

print('Дополнительные книги добавлены успешно!')
