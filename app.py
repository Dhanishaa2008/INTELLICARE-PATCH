from datetime import datetime, timezone
from collections import deque
from threading import Lock
import csv
import io
import random

from flask import Flask, jsonify, render_template, request, Response

app = Flask(__name__)
lock = Lock()
readings = deque(maxlen=500)

def make_demo_reading():
    return {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "heart_rate": round(random.gauss(76, 5), 1),
        "spo2": round(min(100, max(92, random.gauss(98, 1))), 1),
        "temperature": round(random.gauss(36.7, 0.2), 1),
        "ecg": round(512 + random.gauss(0, 55), 1),
        "source": "demo"
    }

def validate_reading(data):
    required = ("heart_rate", "spo2", "temperature", "ecg")
    for key in required:
        if key not in data:
            raise ValueError(f"Missing field: {key}")
        value = float(data[key])
        if not (-100000 <= value <= 100000):
            raise ValueError(f"Invalid value for {key}")
    return {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "heart_rate": float(data["heart_rate"]),
        "spo2": float(data["spo2"]),
        "temperature": float(data["temperature"]),
        "ecg": float(data["ecg"]),
        "source": str(data.get("source", "device"))[:30]
    }

def indicator(item):
    # Illustrative demo rules only; not clinical thresholds or diagnosis.
    flags = []
    if item["heart_rate"] < 50 or item["heart_rate"] > 120:
        flags.append("Heart-rate value outside the demo range")
    if item["spo2"] < 94:
        flags.append("SpO₂ value below the demo reference")
    if item["temperature"] > 38:
        flags.append("Temperature above the demo reference")
    return {
        "status": "Review demo reading" if flags else "No demo flag",
        "flags": flags,
        "disclaimer": "Educational indicator only — not a medical assessment."
    }

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/readings", methods=["GET", "POST"])
def readings_api():
    if request.method == "POST":
        try:
            item = validate_reading(request.get_json(force=True))
        except (ValueError, TypeError) as exc:
            return jsonify({"error": str(exc)}), 400
        with lock:
            readings.append(item)
        return jsonify({"saved": True, "reading": item, "indicator": indicator(item)}), 201

    with lock:
        latest = readings[-1] if readings else None
        history = list(readings)
    return jsonify({"latest": latest, "history": history})

@app.route("/api/demo", methods=["POST"])
def demo_reading():
    item = make_demo_reading()
    with lock:
        readings.append(item)
    return jsonify({"reading": item, "indicator": indicator(item)})

@app.route("/api/export")
def export_csv():
    with lock:
        rows = list(readings)
    output = io.StringIO()
    fields = ["timestamp", "heart_rate", "spo2", "temperature", "ecg", "source"]
    writer = csv.DictWriter(output, fieldnames=fields)
    writer.writeheader()
    writer.writerows(rows)
    return Response(output.getvalue(), mimetype="text/csv",
                    headers={"Content-Disposition": "attachment; filename=intellicare_readings.csv"})

@app.route("/api/health")
def health():
    return jsonify({"status": "ok", "project": "IntelliCare Patch"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
