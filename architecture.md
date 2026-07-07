# Meri Fasal (AgriAdvisor) - System Architecture

## 1. Executive Summary
"Meri Fasal" is an end-to-end AIoT (Artificial Intelligence of Things) platform designed for the ET AI Hackathon 2026. It bridges the gap between low-cost hardware (Arduino UNO) and advanced AI (FastAPI + LLM) to provide farmers with real-time soil health analysis and automated irrigation recommendations in Hindi.

---

## 2. Multi-Tier Architecture

### Tier 1: Perception Layer (Hardware)
*   **Device**: Arduino UNO (ATMega328P).
*   **Sensors**: Soil Moisture Sensor (Analog A0).
*   **Actuators**: 5V Relay + DC Water Pump (Digital Pin 8).
*   **Logic**: Reads analog voltage, maps to percentage, and communicates via USB-Serial.

### Tier 2: Edge Gateway Layer (Laptop Bridge)
*   **Mechanism**: Python Serial-to-Cloud Bridge (`bridge.py`).
*   **Role**: Provides internet connectivity to the non-Wi-Fi Arduino.
*   **Protocol**: Translates `Serial` packets to `HTTPS/JSON` requests.

### Tier 3: Intelligence Layer (Cloud - Render)
*   **Unified Backend**: A modular FastAPI application hosting both IoT and AI services.
*   **Modular AI Engines**:
    *   **Stage Engine**: Detects crop growth phases (e.g., Tillering vs. Flowering) using planting dates and lifecycle models.
    *   **Trend Engine**: Analyzes Mandi (market) price volatility and weather impacts.
    *   **Confidence Engine**: Scores advisory reliability based on data availability (Sensors vs. Models).
    *   **Diagnostic Engine**: Performs PM verification by comparing morning sensor benchmarks against evening ground truth.
*   **Orchestration Layer**: Coordinates the multi-engine pipeline to produce synchronized JSON responses for the Flutter client.
*   **Sarvam AI Integration**: Translates complex AI reasoning into natural Hindi speech (TTS) via Sarvam Edge.

### Tier 4: Interaction Layer (Flutter App)
*   **Role**: The "Dashboard" for the farmer.
*   **Features**: Real-time moisture visualization, Pump override controls, and AI Advisory Cards.

---

### 3. Dataflow Diagram

```mermaid
graph TD
    subgraph "On-Field Hardware"
        S[Moisture Sensor] -->|Analog| UNO[Arduino UNO]
        UNO -->|Relay Control| P[Water Pump]
    end

    subgraph "Edge Gateway (Laptop)"
        UNO <==>|USB Serial| B[Python Bridge]
    end

    subgraph "Unified Cloud Backend (FastAPI)"
        direction TB
        B <==>|HTTPS| API[Unified API Gateway]
        API --> IOT[IoT Manager]
        API --> AI[AI Orchestrator]
        
        subgraph "Modular AI Engines"
            AI --> Stage[Stage Engine]
            AI --> Trend[Mandi/Weather Engine]
            AI --> Diag[PM Diagnostic Engine]
        end
        
        IOT --- DB[(In-Memory DB)]
        AI --- DB
        AI --- Sarvam[Sarvam TTS AI]
    end

    subgraph "Mobile Interface (Flutter)"
        App[Meri Fasal App] <==>|REST API| API
        App -->|Hindi Voice| Speaker((Speaker))
    end
```

---

## 4. Communication Sequence (Irrigation Loop)

1.  **Sense**: Arduino UNO reads `25%` moisture and sends `DATA:25.0` to the Bridge.
2.  **Report**: Bridge sends `POST /iot/update {"moisture": 25.0}` to the Cloud.
3.  **Analyze**: The **AI Engine** detects moisture is below the threshold for the "Wheat - Jointing" stage.
4.  **Advise**: The Flutter App displays a Red Alert and an AI Card: *"Soil is dry. Start Irrigation."*
5.  **Act**: Farmer taps **"Start Irrigation"** $\rightarrow$ App sends `POST /iot/control {"action": "ON"}`.
6.  **Command**: The Bridge polls the Cloud, receives `{"command": "ON"}`, and writes `PUMP_ON` to Serial.
7.  **Execute**: Arduino flips the relay, pump starts, and sends back `CONFIRM:ON`.

---

## 5. AI Reasoning & Localization
*   **Context Awareness**: The AI doesn't just look at moisture; it considers if rain is predicted (Weather API) or if the crop is in a sensitive growth stage.
*   **Closed-Loop Diagnostic**: In the evening, the AI compares the Morning advisory with the IoT sensor deltas. If the pump was "ON" but moisture didn't rise, it diagnoses a **"Leak or Pump Failure"** and alerts the farmer.
*   **Localization**: All UI and AI outputs are dual-language (Hindi/English) to ensure accessibility for local farmers while maintaining technical clarity for the hackathon judges.

---

## 6. Digital Twin & Ground Truth Strategy
The system maintains a "Digital Twin" of the farm's state in the cloud.
- **Ground Truth**: Real-time moisture and pH data from the Arduino sensors override static crop models.
- **Closed-Loop Verification**: The PM pipeline acts as a "Quality Assurance" layer for the AM AI. If the AI recommended 20 minutes of irrigation, but the "Digital Twin" shows no moisture increase, the system flags a potential pump failure or sensor misalignment.
- **Demo Scenarios**: The `demo.py` router allows judges to fast-forward the "Digital Twin" through 130 days of a crop lifecycle in seconds, demonstrating the AI's adaptability from "Germination" to "Harvest."
