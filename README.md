# 🚗 GuardianRoad AI
### Intelligent Road Hazard Detection & Emergency Response System — Pakistan

![Python](https://img.shields.io/badge/Python-3.12-blue)
![YOLOv8](https://img.shields.io/badge/YOLOv8-Ultralytics-red)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-green)

## 📌 About
GuardianRoad AI is an intelligent road safety system built for Pakistani roads.
It combines deep learning road damage detection, live GPS mapping, and
automatic emergency response into one complete platform.

## 🔴 The Problem
- 30,000+ lives lost annually on Pakistani roads
- No intelligent road monitoring system exists in Pakistan
- Average ambulance response time: 45 minutes

## ✅ What It Does
- **AI Detection** — YOLOv8 detects potholes, cracks, road damage from dashcam footage
- **GPS Mapping** — Damage plotted on interactive Pakistan map using Folium
- **Emergency Response** — Instantly finds nearest hospital and rescue station

## 🛠️ Tech Stack
- YOLOv8 (Ultralytics)
- OpenCV
- PyTorch
- Folium + OpenStreetMap
- Streamlit
- Geopy
- Google Colab T4 GPU

## 🚀 How To Run
```bash
pip install -r requirements.txt
streamlit run app.py
```

## 📊 Model Training
- Dataset: RADRoad Anomaly Detection (11,000+ images)
- Epochs: 50
- Hardware: Google Colab T4 GPU
- Training time: ~1 hour
- Classes: RoadDamages, SpeedBump, UnsurfacedRoad, HMV, LMV, Pedestrian

  ## Model Weights
Download trained model (best.pt) from Google Drive:
https://drive.google.com/file/d/120oXG-dkQOlJGFz18cgEwPyk3FPQjrAY/view?usp=sharing

## 🏥 Emergency Database
- 12 Hospitals across Pakistan
- 7 Rescue Stations (1122, Edhi, Chhipa)
- Cities: Hyderabad, Karachi, Lahore, Islamabad, Nawabshah, Sukkur

## 👥 Team
- 23CS007 | 23CS025 | 23CS083
- Mehran University of Engineering & Technology
- Department of Computer Systems Engineering
- AI Subject Project 2026
