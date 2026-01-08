from flask import Flask, render_template
import requests

app = Flask(__name__)

def get_random_quote():
    """
    Получает случайную цитату с ZenQuotes API.
    Возвращает словарь: {'quote': '...', 'author': '...'}
    """
    try:
        response = requests.get("https://zenquotes.io/api/random")
        response.raise_for_status()  # вызовет исключение при ошибке HTTP
        data = response.json()
        # ZenQuotes возвращает список из одного элемента
        quote_data = data[0]
        return {
            'quote': quote_data['q'],
            'author': quote_data['a']
        }
    except Exception as e:
        # На случай ошибки (нет интернета, API недоступен и т.д.)
        return {
            'quote': '“Ошибка загрузки цитаты. Попробуйте обновить страницу.”',
            'author': 'Система'
        }

@app.route('/')
def index():
    quote = get_random_quote()
    return render_template('index.html', quote=quote)

if __name__ == '__main__':
    app.run(debug=True)
