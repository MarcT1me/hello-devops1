# hello-devops1

Учебное веб-приложение «Hello DevOps Calculator» (Flask) курса «Введение в DevOps».

## Запуск

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env_test .env      # указать свободный порт PORT=...
python app.py
```

## Docker

```bash
docker build -t hello-devops:1.0 .
docker run -d -p 8110:8120 hello-devops:1.0
```
