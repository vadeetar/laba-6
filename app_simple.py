"""
Упрощенная версия для тестирования
"""

from flask import Flask, jsonify, render_template_string

app = Flask(__name__)

# Тестовые данные
users = [
    {"id": 1, "name": "Test User 1", "age": 25, "email": "test1@example.com"},
    {"id": 2, "name": "Test User 2", "age": 30, "email": "test2@example.com"},
]

@app.route('/')
def index():
    html = '''
    <!DOCTYPE html>
    <html>
    <head><title>Lab 6 Test</title></head>
    <body>
        <h1>✅ Лабораторная работа №6</h1>
        <h2>Тестирование выполнено успешно!</h2>
        <p>Доступные эндпоинты:</p>
        <ul>
            <li><a href="/">Главная (эта страница)</a></li>
            <li><a href="/api/users">/api/users (JSON API)</a></li>
            <li><a href="/api/users/1">/api/users/1 (Пользователь 1)</a></li>
            <li><a href="/api/health">/api/health (Проверка)</a></li>
        </ul>
    </body>
    </html>
    '''
    return html

@app.route('/api/users')
def get_users():
    return jsonify({
        "status": "success",
        "count": len(users),
        "users": users
    })

@app.route('/api/users/<int:user_id>')
def get_user(user_id):
    user = next((u for u in users if u['id'] == user_id), None)
    if user:
        return jsonify({"status": "success", "user": user})
    return jsonify({"status": "error", "message": "Not found"}), 404

@app.route('/api/health')
def health():
    return jsonify({
        "status": "healthy",
        "service": "Flask API Test",
        "timestamp": "2023-11-15"
    })

if __name__ == '__main__':
    print("="*50)
    print("ТЕСТОВЫЙ СЕРВЕР ЗАПУЩЕН")
    print("URL: http://127.0.0.1:5000")
    print("="*50)
    app.run(debug=True, port=5000)