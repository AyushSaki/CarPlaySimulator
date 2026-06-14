# 🚗 DriveSphere OS

A modern automotive infotainment system prototype built using SwiftUI and FastAPI.

DriveSphere OS simulates the core experience of a next-generation vehicle infotainment platform, featuring a real-time dashboard, navigation system, music center, AI assistant, CarPlay-style launcher, Android Auto mode, and vehicle telemetry simulation.

---

## 📸 Features

### Dashboard

* Real-time vehicle telemetry
* Animated speedometer
* Fuel monitoring
* Battery monitoring
* Engine temperature display
* Distance tracking

### Navigation

* Interactive map interface
* Route visualization
* Navigation dashboard
* Automotive-focused UI

### Music Center

* Spotify-inspired interface
* YouTube Music-inspired interface
* Now Playing screen
* Media control simulation

### AI Assistant

* Vehicle information assistant
* Diagnostic responses
* Navigation assistance
* Driver support simulation

### CarPlay Mode

* Apple CarPlay-inspired launcher
* Quick access to infotainment modules

### Android Auto Mode

* Android Auto-inspired launcher
* Google ecosystem simulation

### Settings

* Connected devices management
* Brightness controls
* Theme selection
* System information

---

## 🏗 Architecture

Frontend:

* SwiftUI
* iOS / iPadOS
* Xcode

Backend:

* Python
* FastAPI

Communication:

* REST API
* JSON

---

## 🛠 Technologies Used

* Swift
* SwiftUI
* Xcode
* Python
* FastAPI
* JSON
* REST APIs
* MapKit

---

## 📂 Project Structure

CarPlaySimulator/

├── backend/

│   ├── main.py

│   └── requirements.txt

├── database/

├── docs/

├── CarPlaySimulator/

│   ├── DashboardView.swift

│   ├── NavigationViewScreen.swift

│   ├── MusicView.swift

│   ├── AIView.swift

│   ├── VehicleView.swift

│   ├── SettingsView.swift

│   ├── AndroidAutoView.swift

│   ├── CarPlayHomeView.swift

│   ├── VehicleData.swift

│   └── VehicleViewModel.swift

└── README.md

---

## 🚀 Installation

### Clone Repository

```bash
git clone https://github.com/AyushSaki/CarPlaySimulator.git
cd CarPlaySimulator
```

---

## Backend Setup

```bash
cd backend

python3 -m venv venv

source venv/bin/activate

pip install fastapi uvicorn

uvicorn main:app --reload
```

Backend runs at:

http://127.0.0.1:8000

---

## Frontend Setup

1. Open Xcode.
2. Open:

CarPlaySimulator/CarPlaySimulator.xcodeproj

3. Select an iPad Simulator.
4. Press Run (⌘ + R).

---

## Reopening The Project

Whenever reopening the project:

### Start Backend

```bash
cd ~/Desktop/CarPlaySimulator/backend

source venv/bin/activate

uvicorn main:app --reload
```

### Start Frontend

```bash
open ~/Desktop/CarPlaySimulator/CarPlaySimulator/CarPlaySimulator.xcodeproj
```

Run the application from Xcode.

---

## Demo Workflow

1. Launch backend server.
2. Launch iPad simulator.
3. Open Dashboard.
4. Observe live vehicle telemetry.
5. Navigate through:

   * Maps
   * Music
   * AI Assistant
   * CarPlay
   * Android Auto
   * Settings

---

## Future Improvements

* Voice-controlled navigation
* Real-time GPS integration
* Vehicle diagnostics engine
* Bluetooth device management
* Cloud synchronization
* AI-powered driving assistant
* Advanced route planning
* EV charging station finder

---

## Author

Ayush Saki

GitHub:
https://github.com/AyushSaki

---

## License

This project is intended for educational, portfolio, and demonstration purposes.

