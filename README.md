# IntelliCare Patch
### An Intelligent Wearable System for Early Cardiovascular Risk Monitoring Using miRNA

IntelliCare Patch is a student research prototype concept that combines physiological monitoring, edge processing, AI/ML-style pattern analysis and IoT-ready data communication. It is based on the Team IntelliCare paper-presentation slides.

> **Research boundary:** This repository demonstrates physiological-data monitoring using simulated readings. The miRNA layer is a **future research component**; no clinical miRNA sensor or molecular measurement is implemented. The dashboard is an educational prototype, not a medical device. It does not diagnose cardiovascular disease or provide medical advice.

## What is included
- Live browser dashboard with heart rate, SpO₂, skin temperature and ECG-style signal visualisation.
- Demo data generator, so the project runs without hardware.
- Flask API to provide readings and accept ESP32/device JSON data.
- Simple explainable monitoring indicator based on configurable example thresholds.
- CSV logging and download.
- ESP32 firmware integration template (physiological sensor acquisition is marked for hardware-specific calibration).
- Research notes describing the future miRNA integration layer.

## Architecture

```text
Physiological sensors (demo or device)
        |
        v
Edge processing: validation / smoothing / signal-quality checks
        |
        v
HTTP API (local Wi-Fi)
        |
        v
Monitoring dashboard + CSV log
        |
        v
Example pattern indicator (NOT diagnosis)

Future research layer: validated miRNA biosensor + clinically validated model
```

## Run locally

### 1. Requirements
- Python 3.10+
- A modern browser

### 2. Install and start
```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000

The dashboard starts in **Demo mode** and generates illustrative readings. Click **Pause demo** to stop the generator. Click **Download CSV** to export readings.

## Send device data
The API accepts JSON at `POST /api/readings`:

```json
{
  "heart_rate": 78,
  "spo2": 98,
  "temperature": 36.7,
  "ecg": 512,
  "source": "esp32"
}
```
Example:
```bash
curl -X POST http://127.0.0.1:5000/api/readings \
  -H "Content-Type: application/json" \
  -d '{"heart_rate":78,"spo2":98,"temperature":36.7,"ecg":512,"source":"esp32"}'
```

The ESP32 and computer must be on the same network. Set `API_URL` in `firmware/intellicare_esp32.ino` to the computer's LAN IP, not `127.0.0.1`.

## Example monitoring indicator
The demo uses broad illustrative thresholds to show how an alert workflow could work. These values are not validated clinical cut-offs and must not be used to make health decisions. A real system requires signal-quality assessment, individual baselines, clinical input, validation and regulatory review.

## Repository structure
```text
IntelliCare-Patch/
├── app.py
├── requirements.txt
├── templates/index.html
├── static/css/style.css
├── static/js/dashboard.js
├── firmware/intellicare_esp32.ino
├── data/sample_readings.csv
├── docs/RESEARCH_NOTES.md
├── docs/TESTING.md
├── .gitignore
└── LICENSE
```

## Future development
1. Integrate and validate ECG, pulse-oximetry and temperature hardware.
2. Add robust motion-artifact and signal-quality handling.
3. Develop a validated molecular sampling and miRNA biosensing subsystem.
4. Collect ethically approved, de-identified research data.
5. Train and independently validate AI/ML models with clinical collaborators.
6. Add secure authentication, encryption and privacy controls before any real deployment.

## Team
**Team IntelliCare** — educational research concept.
