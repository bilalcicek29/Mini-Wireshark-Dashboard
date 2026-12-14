import time
from flask import Flask, jsonify, render_template
import psutil
from geo_helper import get_ip_info

app = Flask(__name__)
ip_stats = {}  # Ekrana basılacak IP özet tablosu


def update_connections():
    now = time.strftime("%H:%M:%S")

    # Aktif ağ bağlantılarındaki karşı IP'leri tara ve sayacı güncelle
    for conn in psutil.net_connections(kind="inet"):
        if not conn.raddr:
            continue

        ip = conn.raddr.ip

        if ip not in ip_stats:
            info = get_ip_info(ip)
            ip_stats[ip] = {
                "ip": ip,
                "country": info["country"],
                "org": info["org"],
                "hits": 0,
                "last_seen": now,
            }

        ip_stats[ip]["hits"] += 1
        ip_stats[ip]["last_seen"] = now


@app.route("/")
def home():
    # Ana panel sayfasını aç
    return render_template("index.html")


@app.route("/api/data")
def api_data():
    # Tarayıcının her 2 saniyede bir çektiği güncel JSON verisi
    update_connections()
    rows = sorted(ip_stats.values(), key=lambda x: x["hits"], reverse=True)
    total_hits = sum(item["hits"] for item in rows)

    return jsonify({
        "ip_count": len(rows),
        "total_hits": total_hits,
        "rows": rows[:25],
    })


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)