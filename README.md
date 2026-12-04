# 🐔 PoultryAI – AI-Based Poultry Farm Monitoring System

### Smart Poultry Farm Monitoring Using Computer Vision and Deep Learning

[🚀 **LIVE DEMO – Try PoultryAI Here**](https://gpzd2mfzchwmgcnryzknjr.streamlit.app/)

[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://gpzd2mfzchwmgcnryzknjr.streamlit.app/)

---

## 📌 Project Overview

**PoultryAI** is an AI-powered poultry farm monitoring system designed to automate hen detection, counting, object tracking, and intruder identification using Computer Vision and Deep Learning.

The system processes uploaded farm videos, detects and tracks hens, identifies potential intruders, and generates annotated output videos with useful monitoring information.

It aims to reduce manual monitoring efforts and support smarter poultry farm management.

## ✨ Key Features

- 🐔 **Automatic Hen Detection:** Detects hens using a custom-trained YOLO model.
- 🔢 **Hen Counting:** Counts detected hens in video frames.
- 🎯 **Object Tracking:** Tracks individual detected objects using ByteTrack.
- 🚨 **Intruder Detection:** Identifies people, cats, and dogs using the YOLO COCO model.
- 🎥 **Video Processing:** Upload and analyze poultry farm videos.
- 📊 **Analytics Dashboard:** Displays monitoring information and detection statistics.
- 📥 **Download Results:** Download processed videos with detection annotations.
- 🌐 **Web-Based Application:** Access the application through a public web browser.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Streamlit | Web application |
| YOLO (Ultralytics) | Object detection |
| ByteTrack | Object tracking |
| OpenCV | Video processing |
| NumPy | Numerical operations |
| Pandas | Data handling |

## 🧠 AI Models

**1. Custom Hen Detection Model**
- Model: `hen_best.pt`
- Used for detecting and counting hens in poultry farm videos.

**2. YOLOv8 Model**
- Model: `yolov8n.pt`
- Used for identifying supported COCO objects, including people, cats, and dogs.

## ⚙️ System Workflow

1. Upload a poultry farm video.
2. Load the trained YOLO detection models.
3. Process video frames using computer vision.
4. Detect hens and potential intruders.
5. Track detected objects using ByteTrack.
6. Generate annotated video output.
7. Display monitoring information and analytics.
8. Download the processed video.

## 📂 Project Structure

```text
PoultryAI/
│
├── app.py
├── hen_best.pt
├── yolov8n.pt
├── requirements.txt
├── README.md
│
└── other project files
```

## 💻 Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Manu701970/AI_Based-Poultry-Farm-Monitoring-Hen-Counting-and-Intruder-Detection-System-.git
```

### 2. Navigate to the project folder

```bash
cd AI_Based-Poultry-Farm-Monitoring-Hen-Counting-and-Intruder-Detection-System-
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🌐 Live Application

Try the deployed application:

**https://gpzd2mfzchwmgcnryzknjr.streamlit.app/**

No local installation is required to try the hosted application. Availability and processing performance depend on the hosting service.

## 🔮 Future Enhancements

- Real-time poultry farm camera monitoring.
- Improved intruder detection with custom-trained models.
- Hen health and activity monitoring.
- Abnormal behavior detection.
- Automated alerts and notifications.
- Cloud-based poultry farm analytics.

## 🎯 Project Objective

The main objective of PoultryAI is to develop an intelligent poultry farm monitoring solution that combines Artificial Intelligence, Deep Learning, and Computer Vision to improve monitoring efficiency and reduce manual work.

## 👨‍💻 Developer

**Manu S.**

Computer Science and Engineering Student

Ambedkar Institute of Technology, Bengaluru

**Areas of Interest:** Artificial Intelligence, Machine Learning, Computer Vision, and Software Development.

---

⭐ If you find this project interesting, consider giving the repository a star!

**GitHub Repository:**  
https://github.com/Manu701970/AI_Based-Poultry-Farm-Monitoring-Hen-Counting-and-Intruder-Detection-System-
