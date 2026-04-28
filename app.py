from __future__ import annotations

import os
import shutil
from pathlib import Path

from flask import Flask, render_template


app = Flask(__name__)
app.config["SEND_FILE_MAX_AGE_DEFAULT"] = 0


def _sync_product_images() -> None:
    src_dir = Path(app.root_path) / "images"
    dst_dir = Path(app.root_path) / "static" / "img" / "products"
    if not src_dir.exists():
        return

    dst_dir.mkdir(parents=True, exist_ok=True)

    for src in src_dir.glob("*.png"):
        dst = dst_dir / src.name
        if (not dst.exists()) or (os.path.getmtime(src) > os.path.getmtime(dst)):
            shutil.copy2(src, dst)


@app.get("/")
def index():
    # In this project, you edit images in /images/*.png.
    # We sync them into /static/img/products/*.png for serving.
    _sync_product_images()

    products = [
        {"id": "1", "name": "Брусчатка «Ромашка» 11/11, 4 см", "price": 2700, "unit": "₸"},
        {"id": "2", "name": "Шестигранник 13/13", "price": 2700, "unit": "₸"},
        {"id": "3", "name": "Керпич (32 шт) — 1 м²", "price": 2700, "unit": "₸"},
        {"id": "4", "name": "Марракеш 13/13, 4 см", "price": 2700, "unit": "₸"},
        {"id": "5", "name": "Марракеш, 4 см", "price": 2700, "unit": "₸"},
        {"id": "6", "name": "Коло Крест 9/9", "price": 2700, "unit": "₸"},
        {"id": "7", "name": "Восьмиграйник", "price": 2700, "unit": "₸"},
        {"id": "8", "name": "Коло Крест", "price": 3000, "unit": "₸"},
        {"id": "9", "name": "Брук, 6 см", "price": 4500, "unit": "₸"},
        {"id": "10", "name": "Дорожный бордюр", "price": 2700, "unit": "₸"},
        {"id": "11", "name": "Поребрик, 1 метр", "price": 1500, "unit": "₸"},
        {"id": "12", "name": "Лоток, 60 см", "price": 800, "unit": "₸"},
        {"id": "13", "name": "Марракеш 13/13 (оранжевый)", "price": 3500, "unit": "₸"},
        {"id": "14", "name": "Керпич цветной 15/30, 5 см", "price": 4000, "unit": "₸"},
        {"id": "15", "name": "Пескоблок 20 — 1 куб (62 шт)", "price": 20000, "unit": "₸"},
        {"id": "16", "name": "Пескоблок 12 — 1 куб (98 шт)", "price": 20000, "unit": "₸"},
        {"id": "17", "name": "Облицовка 30/15 (22 шт)", "price": 2700, "unit": "₸"},
        {"id": "18", "name": "Ромбик 4 см (желтый/коричневый/красный)", "price": 4000, "unit": "₸"},
        {"id": "19", "name": "Керпич прессовый 7 см (серый)", "price": 3500, "unit": "₸"},
        {"id": "20", "name": "Тумба 45/45", "price": 1500, "unit": "₸"},
        {"id": "21", "name": "Тумба 45/45 (красный)", "price": 2700, "unit": "₸"},
        {"id": "22", "name": "Канек 27/40 — 1 метр", "price": 1500, "unit": "₸"},
        {"id": "30", "name": "Кирпич 30/15, 3 см", "price": 3500, "unit": "₸"},
        {"id": "32", "name": "Кирпич размер 12/25", "price": 3000, "unit": "₸"},
        {"id": "33", "name": "Плитка, 3 см", "price": 2700, "unit": "₸"},
        {"id": "34", "name": "Пальма, 5 см", "price": 3000, "unit": "₸"},
        {"id": "36", "name": "Брусчатка 40/40, 5 см", "price": 3000, "unit": "₸"},
    ]
    return render_template("index.html", products=products)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "5000"))
    app.run(host="0.0.0.0", port=port, debug=True)

