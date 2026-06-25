# ReallyWorld — Python (Flask)

Готовый сайт на Flask, собранный из распакованного архива reallyworld.ru.

## Структура

```
python-site/
├── app.py              # Flask-приложение (маршруты + API заказа)
├── wsgi.py             # точка входа для WSGI-хостингов
├── requirements.txt    # зависимости
├── Procfile            # для Render / Heroku-совместимых
├── templates/          # HTML-страницы (index.html и др.)
└── static/             # css, js, images, other (pdf)
```

## Запуск локально (Windows / macOS / Linux)

```bash
cd python-site
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Открыть http://127.0.0.1:5000

## Маршруты

| URL               | Страница                |
|-------------------|-------------------------|
| `/`               | Главная                 |
| `/description`    | Описание                |
| `/support`        | Поддержка               |
| `/rules`          | Правила                 |
| `/payment`        | Способы оплаты          |
| `/donate`         | Донат                   |
| `/news`           | Новости                 |
| `/forum`          | Форум                   |
| `/profile`        | Профиль                 |
| `/anydesk`        | AnyDesk                 |
| `/contacts`       | Контакты                |
| `/api/order`      | POST — приём заказа     |
| `/api/health`     | GET — проверка          |

Заявки пишутся в `orders.jsonl` (одна строка-JSON на заказ).

Пример отправки формы (фронт):

```js
fetch('/api/order', {
  method: 'POST',
  headers: {'Content-Type': 'application/json'},
  body: JSON.stringify({nickname: 'Steve', privilege: 'VIP', email: 's@e.com'})
}).then(r => r.json()).then(console.log)
```

## Деплой

### PythonAnywhere
1. Залить папку `python-site/` в свой домашний каталог.
2. В Web → Add a new web app → Manual configuration → Python 3.11.
3. WSGI file: указать путь к `python-site/wsgi.py` (или вставить
   `from app import app as application`).
4. Static files: URL `/static/` → path `/home/USER/python-site/static`.
5. Reload.

### Beget / Timeweb (Python-хостинг через Passenger/uWSGI)
1. Загрузить папку, выбрать Python 3.11+.
2. Точка входа: `wsgi.py`, переменная — `application`.
3. Установить зависимости: `pip install -r requirements.txt`.

### Render / Railway / Fly.io
- Команда запуска: `gunicorn app:app`
- Build: `pip install -r requirements.txt`

### VPS (Ubuntu + nginx)
```bash
pip install -r requirements.txt
gunicorn app:app --bind 127.0.0.1:8000 --workers 3
# nginx проксирует 80 → 127.0.0.1:8000, /static/ отдаёт напрямую
```

## Замечания

- HTML-страницы — это «слепок» сайта на момент архивации. Динамические
  данные (баланс, авторизация, корзина) не работают — это статическая
  вёрстка. API `/api/order` добавлен как пример живой ручки.
- Абсолютные ссылки `https://reallyworld.ru/...` переписаны на локальные
  `/static/...` и роуты Flask.
- Для реального магазина с оплатой нужно подключить платёжный шлюз
  (ЮKassa, Interkassa, Robokassa) — добавьте маршруты в `app.py`.
