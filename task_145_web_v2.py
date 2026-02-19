#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Задача 145 (Web-версия V2): Улучшенное веб-приложение для TestScores
Более надежная версия с правильной обработкой запросов
"""

import sqlite3
from http.server import HTTPServer, SimpleHTTPRequestHandler
import json
import urllib.parse
import sys


def create_database():
    """Создает базу данных TestScores"""
    with sqlite3.connect("TestScores.db") as conn:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS Scores (
                ScoreID INTEGER PRIMARY KEY AUTOINCREMENT,
                StudentName TEXT NOT NULL,
                Grade TEXT NOT NULL
            )
        """)
        conn.commit()


class TestScoresHandler(SimpleHTTPRequestHandler):
    """Обработчик HTTP запросов"""
    
    def do_GET(self):
        """Обрабатывает GET запросы"""
        try:
            if self.path == '/' or self.path == '/index.html':
                self.send_response(200)
                self.send_header('Content-Type', 'text/html; charset=utf-8')
                self.send_header('Connection', 'close')
                self.end_headers()
                
                html = self.get_html()
                self.wfile.write(html.encode('utf-8'))
                
            elif self.path == '/data':
                self.send_response(200)
                self.send_header('Content-Type', 'application/json; charset=utf-8')
                self.send_header('Connection', 'close')
                self.end_headers()
                
                with sqlite3.connect("TestScores.db") as conn:
                    cursor = conn.cursor()
                    cursor.execute("SELECT ScoreID, StudentName, Grade FROM Scores ORDER BY ScoreID DESC LIMIT 10")
                    records = cursor.fetchall()
                    data = [{"id": r[0], "name": r[1], "grade": r[2]} for r in records]
                    self.wfile.write(json.dumps(data, ensure_ascii=False).encode('utf-8'))
            else:
                self.send_error(404, "Page Not Found")
        except Exception as e:
            print(f"Error in do_GET: {e}", file=sys.stderr)
            self.send_error(500, str(e))
    
    def do_POST(self):
        """Обрабатывает POST запросы"""
        try:
            if self.path == '/add':
                content_length = int(self.headers.get('Content-Length', 0))
                post_data = self.rfile.read(content_length).decode('utf-8')
                params = urllib.parse.parse_qs(post_data)
                
                name = params.get('name', [''])[0].strip()
                grade = params.get('grade', [''])[0].strip()
                
                if name and grade:
                    create_database()
                    with sqlite3.connect("TestScores.db") as conn:
                        cursor = conn.cursor()
                        cursor.execute(
                            "INSERT INTO Scores (StudentName, Grade) VALUES (?, ?)",
                            (name, grade)
                        )
                        conn.commit()
                    
                    self.send_response(200)
                    self.send_header('Content-Type', 'application/json; charset=utf-8')
                    self.send_header('Connection', 'close')
                    self.end_headers()
                    self.wfile.write(json.dumps({"success": True}).encode('utf-8'))
                else:
                    self.send_error(400, "Missing name or grade")
            else:
                self.send_error(404, "Not Found")
        except Exception as e:
            print(f"Error in do_POST: {e}", file=sys.stderr)
            self.send_error(500, str(e))
    
    def log_message(self, format, *args):
        """Логирование запросов"""
        print(f"{self.address_string()} - [{self.log_date_time_string()}] {format%args}")
    
    def get_html(self):
        """Возвращает HTML страницу"""
        return """<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>TestScores</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: 'Segoe UI', Tahoma, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 100vh;
            padding: 20px;
        }
        .container {
            background: white;
            border-radius: 15px;
            box-shadow: 0 15px 50px rgba(0,0,0,0.3);
            padding: 40px;
            width: 100%;
            max-width: 500px;
        }
        h1 {
            text-align: center;
            color: #333;
            margin-bottom: 30px;
            font-size: 32px;
        }
        .form-group {
            margin-bottom: 25px;
        }
        label {
            display: block;
            margin-bottom: 8px;
            color: #555;
            font-weight: 600;
            font-size: 15px;
        }
        input[type="text"] {
            width: 100%;
            padding: 14px 16px;
            border: 2px solid #e0e0e0;
            border-radius: 8px;
            font-size: 15px;
            transition: all 0.3s;
        }
        input[type="text"]:focus {
            outline: none;
            border-color: #667eea;
            box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
        }
        .button-group {
            display: flex;
            gap: 15px;
            margin-top: 30px;
        }
        button {
            flex: 1;
            padding: 14px 24px;
            border: none;
            border-radius: 8px;
            font-size: 16px;
            font-weight: 700;
            cursor: pointer;
            transition: all 0.3s;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }
        .btn-add {
            background: #667eea;
            color: white;
        }
        .btn-add:hover {
            background: #5568d3;
            transform: translateY(-2px);
            box-shadow: 0 8px 20px rgba(102, 126, 234, 0.4);
        }
        .btn-clear {
            background: #f0f0f0;
            color: #333;
        }
        .btn-clear:hover {
            background: #e0e0e0;
            transform: translateY(-2px);
        }
        .message {
            margin-top: 25px;
            padding: 15px;
            border-radius: 8px;
            text-align: center;
            font-weight: 600;
            display: none;
            animation: slideDown 0.3s ease;
        }
        @keyframes slideDown {
            from { opacity: 0; transform: translateY(-10px); }
            to { opacity: 1; transform: translateY(0); }
        }
        .message.success {
            background: #d4edda;
            color: #155724;
            border: 2px solid #c3e6cb;
        }
        .message.error {
            background: #f8d7da;
            color: #721c24;
            border: 2px solid #f5c6cb;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>🎓 TestScores</h1>
        <form id="scoreForm">
            <div class="form-group">
                <label for="studentName">Enter student's name:</label>
                <input type="text" id="studentName" name="studentName" required autocomplete="off">
            </div>
            <div class="form-group">
                <label for="grade">Enter student's grade:</label>
                <input type="text" id="grade" name="grade" required autocomplete="off">
            </div>
            <div class="button-group">
                <button type="submit" class="btn-add">Add</button>
                <button type="button" class="btn-clear" onclick="clearForm()">Clear</button>
            </div>
        </form>
        <div id="message" class="message"></div>
    </div>
    <script>
        document.getElementById('scoreForm').addEventListener('submit', function(e) {
            e.preventDefault();
            const name = document.getElementById('studentName').value.trim();
            const grade = document.getElementById('grade').value.trim();
            if (!name || !grade) {
                showMessage('Заполните все поля!', 'error');
                return;
            }
            fetch('/add', {
                method: 'POST',
                headers: {'Content-Type': 'application/x-www-form-urlencoded'},
                body: 'name=' + encodeURIComponent(name) + '&grade=' + encodeURIComponent(grade)
            })
            .then(response => response.json())
            .then(data => {
                if (data.success) {
                    showMessage('✓ Оценка для ' + name + ' добавлена!', 'success');
                    clearForm();
                } else {
                    showMessage('✗ Ошибка при добавлении!', 'error');
                }
            })
            .catch(error => {
                showMessage('✗ Ошибка соединения!', 'error');
            });
        });
        function clearForm() {
            document.getElementById('studentName').value = '';
            document.getElementById('grade').value = '';
            document.getElementById('studentName').focus();
            hideMessage();
        }
        function showMessage(text, type) {
            const msgDiv = document.getElementById('message');
            msgDiv.textContent = text;
            msgDiv.className = 'message ' + type;
            msgDiv.style.display = 'block';
            setTimeout(hideMessage, 4000);
        }
        function hideMessage() {
            document.getElementById('message').style.display = 'none';
        }
        document.getElementById('studentName').focus();
    </script>
</body>
</html>"""


def main():
    """Запуск сервера"""
    port = 8080
    
    # Создание базы данных
    create_database()
    
    # Настройка сервера
    server_address = ('127.0.0.1', port)
    httpd = HTTPServer(server_address, TestScoresHandler)
    
    print("\n" + "=" * 60)
    print(" " * 15 + "TestScores Web Application")
    print("=" * 60)
    print(f"\n✅ Сервер запущен на http://localhost:{port}")
    print(f"\n👉 Откройте браузер и перейдите по адресу:")
    print(f"   http://localhost:{port}")
    print("\n💡 Для остановки сервера нажмите Ctrl+C")
    print("=" * 60 + "\n")
    
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n\n" + "=" * 60)
        print(" " * 20 + "Сервер остановлен")
        print("=" * 60 + "\n")
        httpd.shutdown()


if __name__ == "__main__":
    main()
