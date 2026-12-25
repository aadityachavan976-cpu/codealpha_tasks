# VISIONX AI
### Advanced Object Detection & Tracking System

🚀 **[OPEN VISIONX AI – LIVE DEMO](https://visionx200.streamlit.app/)**

---

VISIONX AI is an AI-powered computer vision application built using Python, Streamlit, YOLO11n and OpenCV. It detects and tracks objects in images and live webcam feeds, while providing visual analytics and detection history through an interactive web interface.

## Features

- **Overview Dashboard** – View system status and detection statistics.
- **Photo Analytics** – Upload images and detect objects with bounding boxes, class labels and confidence scores.
- **Live Webcam Detection** – Detect and track objects through a live camera feed with Camera ON/OFF controls.
- **Object Tracking** – Track detected objects using YOLO and ByteTrack.
- **Analytics Center** – Explore object distribution, detection statistics and visual summaries.
- **Detection History** – Review previous photo and webcam detection sessions.
- **Settings** – Adjust the detection confidence threshold.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web application |
| YOLO11n (Ultralytics) | Object detection |
| ByteTrack | Object tracking |
| OpenCV | Image and webcam processing |
| NumPy | Numerical operations |
| Plotly | Interactive analytics charts |
| Pillow | Image handling |

## Project Structure

```text
VISIONX_AI/
│
├── assets/
│   ├── models/
│   │   └── output/
│   └── visionx_background.png
│
├── app.py
├── config.py
├── detection_engine.py
├── realtime_engine.py
├── analytics.py
├── requirements.txt
├── README.md
├── .gitignore
└── yolo11n.pt
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/aadityachavan976-cpu/VISIONX_AI.git
```

### 2. Open the project folder

```bash
cd VISIONX_AI
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 6. Run the application

```bash
python -m streamlit run app.py
```

The application will open in your browser at the local Streamlit address.

## YOLO Model

VISIONX AI uses the YOLO11n model (`yolo11n.pt`) for object detection. The model weights are included in the project repository and are used for detecting objects in uploaded images and live webcam feeds.
## Developer

**Developed by Aaditya Chavan**

Third-Year B.E. EXTC Engineering Student

## Project Purpose

This project demonstrates the practical application of computer vision, artificial intelligence, object detection and object tracking through an interactive web application.

---

*VISIONX AI – Turning Computer Vision into Intelligent Insights.*
