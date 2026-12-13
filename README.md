#  Smart Industrial Monitoring System
### AI-Powered Industrial Safety, Surveillance & Hazard Detection

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/YOLO-Ultralytics-00FFFF?style=for-the-badge" />
  <img src="https://img.shields.io/badge/OpenCV-Computer%20Vision-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white" />
  <img src="https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white" />
</p>

<p align="center">
  <b>Transforming Industrial Safety Through Intelligent Computer Vision</b>
</p>

---

##  Overview

The **Smart Industrial Monitoring System** is a computer vision-based project designed to support industrial workplace safety through automated visual monitoring and hazard detection.

By leveraging YOLO-based object detection and computer vision techniques, the project brings together multiple monitoring components aimed at identifying potential workplace safety risks.

The repository includes modules for fire and smoke detection, Personal Protective Equipment (PPE) monitoring, restricted-zone monitoring, and alert-related functionality.

The goal is to explore how AI-powered visual monitoring can contribute to safer, more efficient, and more responsive industrial environments.

##  Key Capabilities

| Module | Description |
|---|---|
| 🔥 Fire & Smoke Detection | YOLO-based fire and smoke detection module |
| 🦺 PPE Monitoring | Dedicated module for personal protective equipment monitoring |
| 🚧 Restricted-Zone Monitoring | Module for monitoring restricted areas |
| 🚨 Alert System | Alert-related functionality and audio alert asset |
| 📋 Violation Tracking | Dedicated violation-related directory |
| 📂 Monitoring Logs | Separate directory for monitoring logs |

##  System Architecture

The following diagram illustrates the repository's major components and their intended roles. It is a high-level architectural representation; exact runtime connections depend on the individual module implementations.

```mermaid
flowchart TB
    A["🎥 Video / Image Input"]

    subgraph APP["Smart Industrial Monitoring System"]
        B["Computer Vision & Detection"]
        C["🔥 Fire and Smoke Detection"]
        D["🦺 PPE Monitoring"]
        E["🚧 Restricted-Zone Monitoring"]

        B --> C
        B --> D
        B --> E

        F["Backend Components"]
        G["Frontend Components"]

        C --> F
        D --> F
        E --> F

        F -.-> G
    end

    H["🚨 Alerts"]
    I["📋 Violations"]
    J["📁 Monitoring Logs"]

    A --> B
    F --> H
    F --> I
    F --> J

    style APP fill:#101b2d,stroke:#3b82f6,color:#ffffff
```

##  Detection Workflow

The general monitoring workflow can be represented as follows:

```mermaid
flowchart TD
    A(["Start"]) --> B["Capture Image / Video"]
    B --> C["Process Visual Input"]
    C --> D["Run Detection Module"]

    D --> E{"Potential Safety Issue?"}

    E -->|Yes| F["Identify Detection Category"]
    E -->|No| G["Continue Monitoring"]

    F --> H["Alert / Violation Handling"]
    H --> I["Log Relevant Information"]

    I --> G
    G --> B
```

##  Project Screenshots

### 1. Fire & Smoke Detection

<img width="532" height="752" alt="image" src="https://github.com/user-attachments/assets/88efbd90-747c-4e59-ad3d-277a063561de" />
<img width="1280" height="720" alt="image" src="https://github.com/user-attachments/assets/9099bd01-a6ff-444f-8ec3-768188fe03f1" />

### 2. PPE Monitoring
<img width="484" height="764" alt="image" src="https://github.com/user-attachments/assets/d4edbb22-798e-49bf-b8dd-65aea5ec37df" />
<img width="560" height="700" alt="image" src="https://github.com/user-attachments/assets/c0ccd6c7-922d-4e04-bc04-0972c90f5891" />

### 3. Restricted-Zone Monitoring
<img width="480" height="744" alt="image" src="https://github.com/user-attachments/assets/da062fa2-8d77-45d7-9007-830a4e88f0a4" />
<img width="552" height="700" alt="image" src="https://github.com/user-attachments/assets/ed417b57-d4c2-42eb-a515-19651b4331d1" />

---

##  Technology Stack

The technologies identified in the repository include:

| Technology | Purpose |
|---|---|
| Python | Primary programming language |
| Ultralytics YOLO | Object detection framework |
| OpenCV | Image and video processing |
| NumPy | Numerical operations |
| SimpleAudio | Optional audio alert playback |
| Playsound | Optional audio playback fallback |

<p align="left">
  <img src="https://skillicons.dev/icons?i=python,opencv,numpy,git,github" />
</p>

##  Repository Structure

```text
Smart-Industrial-Monitoring-System/
│
├── alerts/
│
├── backend/
│
├── dataset/
│
├── fire-and-smoke-detection-yolov8/
│
├── frontend/
│
├── logs/
│
├── ppe_module/
│
├── restricted_zone/
│
├── test/
│
├── violations/
│
├── .gitignore
├── alert.wav
├── check_image.py
├── detect_debug.py
├── requirements.txt
├── webcam_detect.py
├── yolo11n.pt
│
└── README.md
```

## ⚙️ Installation & Setup

Follow these steps to set up the project locally.

### Prerequisites

- Python installed on your system.
- Git installed and configured.
- A webcam or compatible video input if using webcam-based detection.
- VS Code or another Python-compatible IDE (optional).

### Step 1: Clone the Repository

```bash
git clone https://github.com/mandrita16/Smart-Industrial-Monitoring-System.git
```

Navigate to the project directory:

```bash
cd Smart-Industrial-Monitoring-System
```

### Step 2: Create a Virtual Environment

**Windows:**

```bash
python -m venv venv
venv\Scripts\activate
```

**Linux / macOS:**

```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

Upgrade pip:

```bash
python -m pip install --upgrade pip
```

Install the project dependencies:

```bash
pip install -r requirements.txt
```

The requirements file includes:

```text
ultralytics
opencv-python
numpy
simpleaudio
playsound
```

### Step 4: Explore the Detection Scripts

The repository includes the following root-level scripts:

```text
check_image.py
detect_debug.py
webcam_detect.py
```

Inspect their configurations and execution instructions before running them.

For example, to inspect the webcam detection script:

```bash
python webcam_detect.py
```

**Note:** The exact execution requirements, model paths, camera configuration, and module-specific setup should be checked in the corresponding source files.

##  Potential Applications

- Manufacturing facilities
- Industrial production units
- Warehouses and storage facilities
- Construction environments
- Workplace safety monitoring
- Industrial surveillance systems

##  Future Scope

Potential areas for further development include:

- Real-time monitoring dashboards.
- Improved detection accuracy and model optimization.
- Advanced incident analytics and reporting.
- Integration with external notification services.
- Historical safety-event visualization.
- Scalable multi-camera monitoring.
- Improved monitoring performance for industrial environments.

##  Contributions

Contributions, suggestions, and improvements are welcome.

If you would like to contribute:

1. Fork the repository.
2. Create a feature branch.
3. Commit your changes.
4. Push the branch.
5. Open a Pull Request.

---

<p align="center">
  <b>Building Safer Industrial Environments with AI & Computer Vision.</b>
</p>

<p align="center">
  ⭐ If you find this project interesting, consider giving the repository a star!
</p>

