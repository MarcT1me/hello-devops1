import os

from dotenv import load_dotenv
from flask import Flask, render_template_string, request

load_dotenv()

app = Flask(__name__)

PORT = int(os.getenv("PORT", "8000"))

OPERATIONS = {
    "add": ("+", lambda a, b: a + b),
    "sub": ("−", lambda a, b: a - b),
    "mul": ("×", lambda a, b: a * b),
    "div": ("÷", lambda a, b: a / b),
}

HTML = """
<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Hello DevOps — калькулятор</title>
    <style>
        body {
            font-family: "Segoe UI", Arial, sans-serif;
            max-width: 620px;
            margin: 40px auto;
            padding: 20px;
            text-align: center;
            background: linear-gradient(160deg, #e8f1ff 0%, #f7faff 100%);
            color: #1e2a3d;
            min-height: 100vh;
        }
        .box {
            background: #ffffff;
            padding: 28px;
            border-radius: 16px;
            border: 1px solid #d6e4fb;
            box-shadow: 0 10px 30px rgba(37, 99, 235, 0.10);
        }
        h1 { color: #1d4ed8; margin: 0 0 6px; }
        .subtitle { color: #5b6b85; margin: 0 0 24px; line-height: 1.5; }
        .row { display: flex; justify-content: center; align-items: center; gap: 12px; }
        input[type="number"] {
            width: 120px;
            padding: 12px;
            font-size: 18px;
            text-align: center;
            border: 1px solid #bcd0f2;
            border-radius: 10px;
        }
        .ops { margin-top: 18px; display: flex; justify-content: center; gap: 10px; }
        .ops button {
            width: 56px;
            height: 48px;
            font-size: 22px;
            font-weight: bold;
            color: #fff;
            border: none;
            border-radius: 10px;
            cursor: pointer;
            transition: transform .1s, box-shadow .2s;
        }
        .ops button:hover { transform: translateY(-2px); box-shadow: 0 6px 14px rgba(0, 0, 0, .15); }
        .add { background: #2563eb; }
        .sub { background: #0ea5e9; }
        .mul { background: #4f46e5; }
        .div { background: #0f766e; }
        .result { margin-top: 24px; min-height: 32px; font-size: 22px; font-weight: bold; color: #1d4ed8; }
        .error { color: #b91c1c; background: #fee2e2; padding: 6px 12px; border-radius: 8px; }
        footer { margin-top: 22px; font-size: 13px; color: #7b8aa3; }
    </style>
</head>
<body>
    <div class="box">
        <h1>Hello DevOps</h1>
        <p class="subtitle">
            Калькулятор: сложение, вычитание, умножение и деление.<br>
            Введите два числа и нажмите кнопку нужной операции.
        </p>
        <form method="POST">
            <div class="row">
                <input type="number" name="a" step="any" placeholder="Число 1" value="{{ a }}" required>
                <input type="number" name="b" step="any" placeholder="Число 2" value="{{ b }}" required>
            </div>
            <div class="ops">
                <button class="add" name="op" value="add" title="Сложение">+</button>
                <button class="sub" name="op" value="sub" title="Вычитание">−</button>
                <button class="mul" name="op" value="mul" title="Умножение">×</button>
                <button class="div" name="op" value="div" title="Деление">÷</button>
            </div>
        </form>
        <div class="result">
            {% if error %}<span class="error">{{ error }}</span>
            {% elif expr %}{{ expr }}{% endif %}
        </div>
        <footer>Доработал: Шестаков Тимур, гр. 4.407-1 · команда 154</footer>
    </div>
</body>
</html>
"""


def fmt(x):
    return int(x) if float(x).is_integer() else round(x, 10)


@app.route("/", methods=["GET", "POST"])
def index():
    a = b = expr = error = ""
    if request.method == "POST":
        try:
            a = float(request.form.get("a", ""))
            b = float(request.form.get("b", ""))
            sign, func = OPERATIONS.get(request.form.get("op", "add"), OPERATIONS["add"])
            if sign == "÷" and b == 0:
                error = "Ошибка: деление на ноль!"
            else:
                expr = f"{fmt(a)} {sign} {fmt(b)} = {fmt(func(a, b))}"
            a, b = fmt(a), fmt(b)
        except ValueError:
            error = "Ошибка: введите корректные числа."
    return render_template_string(HTML, a=a, b=b, expr=expr, error=error)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=PORT, debug=True)
