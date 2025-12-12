from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    features = [
        'Адаптивный дизайн',
        'Современные компоненты', 
        'Готовые стили',
        'Мобильная верстка'
    ]
    return render_template('bootstrap_index.html',
                         title='Bootstrap Demo',
                         features=features)

if __name__ == '__main__':
    print("="*60)
    print("Bootstrap приложение запущено")
    print("Откройте: http://127.0.0.1:5001")
    print("="*60)
    app.run(debug=True, port=5001)