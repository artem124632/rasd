"""
ReallyWorld — Flask-приложение для статичного сайта + простые API-эндпоинты.

Запуск локально:
    pip install -r requirements.txt
    python app.py
    # → http://127.0.0.1:5000

Деплой на хостинг (PythonAnywhere, Beget, Timeweb, Render, любой WSGI):
    gunicorn app:app --bind 0.0.0.0:8000
"""
import json
import os
from datetime import datetime
from pathlib import Path

from flask import Flask, render_template, request, jsonify, send_from_directory, abort

BASE_DIR = Path(__file__).parent
ORDERS_FILE = BASE_DIR / "orders.jsonl"

app = Flask(__name__, static_folder="static", template_folder="templates")

# Соответствие URL → шаблон. Главная и несколько внутренних страниц.
PAGES = {
    "/":              "index.html",
    "/description":   "page_21716df007.html",
    "/support":       "page_84f938fd8a.html",
    "/rules":         "page_9a42b2aa73.html",
    "/payment":       "page_9d32cec47b.html",
    "/donate":        "page_9dec664db9.html",
    "/news":          "page_aa3ea65360.html",
    "/forum":         "page_adc46f8845.html",
    "/profile":       "page_dda190db92.html",
    "/anydesk":       "page_e1e2d8912c.html",
    "/contacts":      "page_f7e3b5013f.html",
}


@app.route("/", defaults={"path": ""})
@app.route("/<path:path>")
def serve_page(path: str):
    url = "/" + path.rstrip("/")
    if url == "/":
        tpl = PAGES["/"]
    elif url in PAGES:
        tpl = PAGES[url]
    else:
        # отдать страницу 404 (используем главную как fallback-шаблон)
        abort(404)
    return render_template(tpl)


@app.route("/other/<path:filename>")
def serve_other(filename):
    """PDF (оферта, политика и т.д.) и прочие файлы из other/."""
    return send_from_directory(BASE_DIR / "static" / "other", filename)


# ---------- Простой API для формы заказа доната ----------
@app.post("/api/order")
def api_order():
    data = request.get_json(silent=True) or request.form.to_dict()
    nick = (data.get("nickname") or "").strip()
    privilege = (data.get("privilege") or "").strip()
    email = (data.get("email") or "").strip()

    if not nick or not privilege:
        return jsonify({"ok": False, "error": "nickname и privilege обязательны"}), 400

    record = {
        "ts": datetime.utcnow().isoformat() + "Z",
        "nickname": nick,
        "privilege": privilege,
        "email": email,
        "ip": request.headers.get("X-Forwarded-For", request.remote_addr),
    }
    with ORDERS_FILE.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")

    return jsonify({"ok": True, "message": "Заказ принят. Мы свяжемся с вами."})


@app.get("/api/health")
def health():
    return {"status": "ok"}


@app.errorhandler(404)
def not_found(_e):
    return render_template(PAGES["/"]), 404


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)
