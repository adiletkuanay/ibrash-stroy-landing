# Ибраш Строй — одностраничный сайт (Flask)

Одностраничный сайт в стиле Tilda: липкий хэдер, якорные ссылки на блоки, hero с формой быстрого расчёта, секции «Марки», «Услуги», «Изделия», «Контакты», кнопка WhatsApp и телефон.

## Запуск

```bash
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Откройте `http://127.0.0.1:5000/`.

## Демо в интернете (Render)

1) Залейте проект в GitHub.

2) В Render создайте **New → Web Service** и выберите репозиторий.

3) Настройки:
- **Build Command**: `pip install -r requirements.txt`
- **Start Command**: `gunicorn app:app --bind 0.0.0.0:$PORT`

После деплоя Render даст публичную ссылку вида `https://<name>.onrender.com`.

Примечание: `gunicorn` нужен для Render (Linux). На Windows локально запускайте через `python app.py`.

## Что менять под вас

- `templates/index.html`:
  - тексты, цены, список изделий/услуг, телефон/WhatsApp, email, адрес
- `static/css/styles.css`:
  - цвета, отступы, сетки
- `static/js/main.js`:
  - логика формы (сейчас открывает WhatsApp с готовым сообщением)

