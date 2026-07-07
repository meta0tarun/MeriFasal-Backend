# Meri Fasal IoT System Setup Guide (Arduino UNO Version)

This guide explains how to set up the hardware (Arduino UNO + Moisture Sensor + Pump) and the IoT Bridge system to work with the **Meri Fasal** app.

---

## 1. Hardware Requirements
- **Microcontroller**: Arduino UNO.
- **Sensor**: Soil Moisture Sensor (Analog).
- **Actuator**: 5V Relay Module + Water Pump.
- **Connectivity**: USB Cable (to Laptop).
- **Power**: Laptop USB (for UNO) + External battery/adapter for the pump.

---

## 2. System Architecture
Since the Arduino UNO lacks Wi-Fi, it uses your laptop as a gateway:
**[Arduino UNO]** --(USB Serial)--> **[Laptop Bridge Script]** --(Internet)--> **[Render Server]**

---

## 3. Arduino UNO Setup
1. Open `uno_firmware.ino` in the Arduino IDE.
2. Connect your UNO to your laptop.
3. Select **Tools > Board > Arduino Uno** and the correct **Port**.
4. Click **Upload**.

**Wiring:**
- Moisture Sensor `VCC` -> `5V`, `GND` -> `GND`, `Signal` -> `A0`.
- Relay Module `VCC` -> `5V`, `GND` -> `GND`, `IN` -> `Pin 8`.

---

## 4. Laptop Bridge Setup
The bridge script forwards data from your USB port to the cloud.

1. **Install Python** on your laptop.
2. **Install Dependencies**:
   ```bash
   pip install pyserial requests
   ```
3. **Configure `bridge.py`**:
   - Open `bridge.py` in a text editor.
   - Set `SERIAL_PORT` to your Arduino's port (e.g., `'COM3'` on Windows or `'/dev/ttyACM0'` on Linux).
   - Set `SERVER_URL` to your deployed Render URL.
4. **Run the Bridge**:
   ```bash
   python bridge.py
   .venv\Scripts\activate
   ```

---

## 5. Deployment to Render (FastAPI Server)
1. Push the `Backend` folder to GitHub.
2. Log in to [Render.com](https://render.com).
3. Create a **New Web Service**.
4. Configuration:
   - **Root Directory**: `Backend`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn main:app --host 0.0.0.0 --port $PORT`
5. Copy the generated URL and paste it into the Flutter app's `.env` file under `IOT_SERVER_URL`.

---

## 6. API Endpoints
- `GET /iot/status`: Returns latest moisture and pump state.
- `POST /iot/control`: App calls this to queue `ON/OFF` commands.
- `POST /iot/update`: Bridge calls this to push sensor data.
