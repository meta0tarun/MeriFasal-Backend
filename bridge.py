import serial
import requests
import time
import json

# --- CONFIGURATION ---
# Replace with your Arduino's COM port (e.g., 'COM3' on Windows or '/dev/ttyUSB0' on Linux)
SERIAL_PORT = 'COM5'
BAUD_RATE = 9600
# Replace with your Render IoT Backend URL
SERVER_URL = "https://merifasal-backend.onrender.com"

def run_bridge():
    print(f"Starting Bridge: {SERIAL_PORT} <-> {SERVER_URL}")

    try:
        ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=1)
        time.sleep(2)  # Wait for Arduino to reset
        print("Connected to Arduino.")
    except Exception as e:
        print(f"Error opening serial port: {e}")
        return

    while True:
        try:
            # 1. Read from Arduino
            if ser.in_waiting > 0:
                line = ser.readline().decode('utf-8').strip()

                # Handle Data from Sensor
                if line.startswith("DATA:"):
                    moisture = line.split(":")[1]
                    print(f"Sensor Data: {moisture}%")

                    # Forward to Server
                    try:
                        resp = requests.post(
                            f"{SERVER_URL}/iot/update",
                            json={"moisture": float(moisture)}
                        )

                        # Check for commands from Server
                        command = resp.json().get("command", "NONE")
                        if command != "NONE":
                            print(f"Server Command: {command}")
                            if command == "ON":
                                ser.write(b"PUMP_ON\n")
                            elif command == "OFF":
                                ser.write(b"PUMP_OFF\n")

                    except Exception as e:
                        print(f"Server Error: {e}")

                # Handle Confirmation from Arduino
                elif line.startswith("CONFIRM:"):
                    status = line.split(":")[1]
                    print(f"Pump Status Confirmed: {status}")
                    try:
                        requests.post(
                            f"{SERVER_URL}/iot/confirm",
                            json={"action": status}
                        )
                    except Exception as e:
                        print(f"Server Error during confirm: {e}")

            time.sleep(0.1)
        except KeyboardInterrupt:
            print("Stopping Bridge...")
            break
        except Exception as e:
            print(f"Unexpected Error: {e}")
            time.sleep(1)

if __name__ == "__main__":
    run_bridge()
