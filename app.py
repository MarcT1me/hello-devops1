import os

from dotenv import load_dotenv
from flask import Flask, render_template_string, request

load_dotenv()

app = Flask(__name__)

PORT = int(os.getenv("PORT", "8000"))

HTML = """
<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Hello DevOps</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            max-width: 600px;
            margin: 40px auto;
            padding: 20px;
            text-align: center;
            background-color: #f4f4f4;
            color: #222;
        }
        .box {
            background: #fff;
            padding: 25px;
            border-radius: 8px;
            box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
        }
        input[type="number"] {
            width: 110px;
            padding: 10px;
            font-size: 18px;
            text-align: center;
        }
        button {
            margin-top: 15px;
            padding: 10px 24px;
            font-size: 18px;
            cursor: pointer;
        }
        .result {
            margin-top: 20px;
            font-size: 22px;
            font-weight: bold;
        }
        .error { color: #c00; }
    </style>
</head>
<body>
    <div class="box">
        <h1>Hello DevOps</h1>
        <p>Введите два числа и нажмите «Сложить».</p>
        <form method="POST">
            <input type="number" name="a" step="any" placeholder="Число 1" value="{{ a }}" required>
            +
            <input type="number" name="b" step="any" placeholder="Число 2" value="{{ b }}" required>
            <br>
            <button type="submit">Сложить</button>
        </form>
        <div class="result">
            {% if result != "" %}Результат: {{ result }}{% endif %}
            {% if error %}<span class="error">{{ error }}</span>{% endif %}
        </div>
    </div>
</body>
</html>
"""


@app.route("/", methods=["GET", "POST"])
def index():
    a = b = result = error = ""
    if request.method == "POST":
        try:
            a = float(request.form.get("a", ""))
            b = float(request.form.get("b", ""))
            result = a + b
            if result.is_integer():
                result = int(result)
        except ValueError:
            error = "Ошибка: введите корректные числа."
    return render_template_string(HTML, a=a, b=b, result=result, error=error)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=PORT, debug=True)
