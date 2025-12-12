"""
Лабораторная работа №6 - ВСЕ задания в одном файле
"""

from flask import Flask, render_template, request, redirect, url_for, jsonify
from datetime import datetime

app = Flask(__name__)

# Данные для основного приложения
users = [
    {"id": 1, "name": "Иван Иванов", "age": 25, "email": "ivan@example.com", "city": "Москва"},
    {"id": 2, "name": "Мария Петрова", "age": 30, "email": "maria@example.com", "city": "Санкт-Петербург"},
    {"id": 3, "name": "Алексей Сидоров", "age": 22, "email": "alex@example.com", "city": "Новосибирск"},
]

@app.route('/')
def index():
    """Задание 1: Hello World + Задание 3: CSS"""
    return render_template('index.html',
                         title='Главная страница',
                         users_count=len(users),
                         current_year=datetime.now().year)

@app.route('/about')
def about():
    """Страница 'О проекте'"""
    return render_template('about.html',
                         title='О проекте',
                         current_year=datetime.now().year)

@app.route('/bootstrap')
def bootstrap_demo():
    """Задание 5: Страница с Bootstrap"""
    features = [
        'Адаптивный дизайн',
        'Современные компоненты',
        'Готовые стили', 
        'Мобильная верстка'
    ]
    return render_template('bootstrap_index.html',
                         title='Bootstrap Demo',
                         features=features)

@app.route('/users')
def show_users():
    """Список пользователей"""
    return render_template('users.html',
                         users=users,
                         title='Пользователи',
                         current_year=datetime.now().year)

@app.route('/user/<int:user_id>')
def user_profile(user_id):
    """Профиль пользователя"""
    user = next((u for u in users if u['id'] == user_id), None)
    if user:
        return render_template('user_profile.html',
                             user=user,
                             title=f"Профиль: {user['name']}",
                             current_year=datetime.now().year)
    return "Пользователь не найден", 404

@app.route('/add_user', methods=['GET', 'POST'])
def add_user():
    """GET/POST обработка"""
    if request.method == 'POST':
        name = request.form.get('name')
        age = request.form.get('age')
        email = request.form.get('email')
        
        if name and age and email:
            new_id = max([u['id'] for u in users], default=0) + 1
            users.append({
                'id': new_id,
                'name': name,
                'age': int(age),
                'email': email,
                'city': request.form.get('city', 'Не указан')
            })
            return redirect(url_for('show_users'))
    
    return render_template('add_user.html',
                         title='Добавить пользователя',
                         current_year=datetime.now().year)

@app.route('/api/users')
def api_get_users():
    """REST API"""
    return jsonify({
        'status': 'success',
        'count': len(users),
        'users': users
    })

@app.route('/api/users/<int:user_id>')
def api_get_user(user_id):
    """API: Получить пользователя по ID"""
    user = next((u for u in users if u['id'] == user_id), None)
    if user:
        return jsonify({'status': 'success', 'user': user})
    return jsonify({'status': 'error', 'message': 'User not found'}), 404

@app.route('/api/health')
def api_health():
    """Проверка здоровья API"""
    return jsonify({
        'status': 'healthy',
        'service': 'Flask API',
        'version': '1.0.0'
    })

if __name__ == '__main__':
    print("\n" + "="*60)
    print("ЛАБОРАТОРНАЯ РАБОТА №6 - ВСЕ ЗАДАНИЯ")
    print("="*60)
    print("Сервер запущен: http://127.0.0.1:5000")
    print("\nМаршруты:")
    print("• /              - Главная (Flask + CSS)")
    print("• /about         - О проекте")
    print("• /bootstrap     - Bootstrap демо")
    print("• /users         - Пользователи")
    print("• /add_user      - Форма (GET/POST)")
    print("• /api/users     - REST API")
    print("="*60)
    app.run(debug=True)