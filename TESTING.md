# Testing checklist

## Local software
- [ ] `pip install -r requirements.txt` completes.
- [ ] `python app.py` starts the Flask server.
- [ ] Dashboard opens at `http://127.0.0.1:5000`.
- [ ] Demo values update approximately every two seconds.
- [ ] Pause and resume controls work.
- [ ] CSV download opens and contains a header plus recorded samples.
- [ ] `GET /api/health` returns `{"status":"ok",...}`.
- [ ] `POST /api/readings` accepts a valid JSON sample.
- [ ] Missing fields return HTTP 400.

## Hardware integration
- [ ] ESP32 connects to the configured Wi-Fi network.
- [ ] `API_URL` points to the host computer's LAN address.
- [ ] ECG module output is connected to a suitable ESP32 ADC input and common ground.
- [ ] Pulse-oximeter and temperature sensor libraries are integrated and tested separately.
- [ ] Sensor values are checked against appropriate reference equipment before research use.

Do not test this prototype as a substitute for medical monitoring or clinical equipment.
