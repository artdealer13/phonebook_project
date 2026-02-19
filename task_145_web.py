#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Задача 145 (Web-версия): Веб-приложение для управления тестовыми оценками
Создает простой веб-интерфейс для ввода имен студентов и их оценок
с сохранением в базу данных SQL TestScores.
"""

import sqlite3
from http.server import HTTPServer, BaseHTTPRequestHandler
import json
import urllib.parse


class TestScoresHandler(BaseHTTPRequestHandler):
    """Обработчик HTTP запросов для TestScores приложения"""
    
    def create_database(self):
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
    
    def do_GET(self):
        """Обрабатывает GET запросы"""
        if self.path == '/':
            self.send_response(200)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            
            html = """
<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>TestScores</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 100vh;
            padding: 20px;
        }
        
        .container {
            background: white;
            border-radius: 10px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.2);
            padding: 40px;
            width: 100%;
            max-width: 500px;
        }
        
        h1 {
            text-align: center;
            color: #333;
            margin-bottom: 30px;
            font-size: 28px;
        }
        
        .form-group {
            margin-bottom: 25px;
        }
        
        label {
            display: block;
            margin-bottom: 8px;
            color: #555;
            font-weight: 500;
            font-size: 14px;
        }
        
        input[type="text"] {
            width: 100%;
            padding: 12px 15px;
            border: 2px solid #e0e0e0;
            border-radius: 5px;
            font-size: 14px;
            transition: border-color 0.3s;
        }
        
        input[type="text"]:focus {
            outline: none;
            border-color: #667eea;
        }
        
        .button-group {
            display: flex;
            gap: 15px;
            margin-top: 30px;
        }
        
        button {
            flex: 1;
            padding: 12px 20px;
            border: none;
            border-radius: 5px;
            font-size: 16px;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.3s;
        }
        
        .btn-add {
            background: #667eea;
            color: white;
        }
        
        .btn-add:hover {
            background: #5568d3;
            transform: translateY(-2px);
            box-shadow: 0 5px 15px rgba(102, 126, 234, 0.4);
        }
        
        .btn-clear {
            background: #e0e0e0;
            color: #333;
        }
        
        .btn-clear:hover {
            background: #d0d0d0;
            transform: translateY(-2px);
        }
        
        .message {
            margin-top: 20px;
            padding: 12px;
            border-radius: 5px;
            text-align: center;
            font-weight: 500;
            display: none;
        }
        
        .message.success {
            background: #d4edda;
            color: #155724;
            border: 1px solid #c3e6cb;
        }
        
        .message.error {
            background: #f8d7da;
            color: #721c24;
            border: 1px solid #f5c6cb;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>🎓 TestScores</h1>
        
        <form id="scoreForm">
            <div class="form-group">
                <label for="studentName">Enter student's name:</label>
                <input type="text" id="studentName" name="studentName" required>
            </div>
            
            <div class="form-group">
                <label for="grade">Enter student's grade:</label>
                <input type="text" id="grade" name="grade" required>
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
                showMessage('Пожалуйста, заполните все поля!', 'error');
                return;
            }
            
            fetch('/add', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/x-www-form-urlencoded',
                },
                body: `name=${encodeURIComponent(name)}&grade=${encodeURIComponent(grade)}`
            })
            .then(response => response.json())
            .then(data => {
                if (data.success) {
                    showMessage(`✓ Оценка для студента ${name} добавлена!`, 'success');
                    clearForm();
                } else {
                    showMessage('✗ Ошибка при добавлении записи!', 'error');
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
            
            setTimeout(() => {
                hideMessage();
            }, 3000);
        }
        
        function hideMessage() {
            document.getElementById('message').style.display = 'none';
        }
    </script>
</body>
</html>
            """
            self.wfile.write(html.encode('utf-8'))
        
        elif self.path == '/data':
            # Получение всех записей из базы
            try:
                with sqlite3.connect("TestScores.db") as conn:
                    cursor = conn.cursor()
                    cursor.execute("SELECT ScoreID, StudentName, Grade FROM Scores ORDER BY ScoreID")
                    records = cursor.fetchall()
                
                self.send_response(200)
                self.send_header('Content-type', 'application/json')
                self.end_headers()
                
                data = [{"id": r[0], "name": r[1], "grade": r[2]} for r in records]
                self.wfile.write(json.dumps(data, ensure_ascii=False).encode('utf-8'))
            except Exception as e:
                self.send_error(500, str(e))
        else:
            self.send_error(404)
    
    def do_POST(self):
        """Обрабатывает POST запросы"""
        if self.path == '/add':
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length).decode('utf-8')
            params = urllib.parse.parse_qs(post_data)
            
            name = params.get('name', [''])[0]
            grade = params.get('grade', [''])[0]
            
            if name and grade:
                try:
                    self.create_database()
                    with sqlite3.connect("TestScores.db") as conn:
                        cursor = conn.cursor()
                        cursor.execute(
                            "INSERT INTO Scores (StudentName, Grade) VALUES (?, ?)",
                            (name, grade)
                        )
                        conn.commit()
                    
                    self.send_response(200)
                    self.send_header('Content-type', 'application/json')
                    self.end_headers()
                    self.wfile.write(json.dumps({"success": True}).encode('utf-8'))
                except Exception as e:
                    self.send_response(500)
                    self.send_header('Content-type', 'application/json')
                    self.end_headers()
                    self.wfile.write(json.dumps({"success": False, "error": str(e)}).encode('utf-8'))
            else:
                self.send_error(400, "Missing parameters")
        else:
            self.send_error(404)
    
    def log_message(self, format, *args):
        """Отключает стандартный вывод логов"""
        pass


def main():
    """Главная функция для запуска веб-сервера"""
    port = 8080
    server = HTTPServer(('localhost', port), TestScoresHandler)
    
    print("\n" + "=" * 60)
    print(" " * 15 + "TestScores Web Application")
    print("=" * 60)
    print(f"\n✓ Сервер запущен на http://localhost:{port}")
    print("\n👉 Откройте браузер и перейдите по адресу:")
    print(f"   http://localhost:{port}")
    print("\n💡 Для остановки сервера нажмите Ctrl+C")
    print("=" * 60 + "\n")
    
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n\n" + "=" * 60)
        print(" " * 20 + "Сервер остановлен")
        print("=" * 60 + "\n")
        server.shutdown()


if __name__ == "__main__":
    main()
