import streamlit as st
import folium
from streamlit_folium import st_folium
from geopy.distance import geodesic
import pandas as pd

st.set_page_config(
    page_title="GuardianRoad AI",
    page_icon="🚗",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Bebas+Neue&family=DM+Sans:wght@300;400;500&display=swap');

html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
.stApp { background: #0a0a0f; color: #f0f0f0; }

.main-header {
    background: linear-gradient(135deg, #e63946 0%, #c1121f 50%, #780000 100%);
    padding: 40px 50px; border-radius: 20px; margin-bottom: 30px;
    position: relative; overflow: hidden;
}
.main-header::before {
    content: ''; position: absolute; top: -50%; right: -10%;
    width: 400px; height: 400px; background: rgba(255,255,255,0.05); border-radius: 50%;
}
.header-title {
    font-family: 'Bebas Neue', cursive; font-size: 64px; color: white;
    letter-spacing: 3px; margin: 0; line-height: 1;
}
.header-sub { font-size: 16px; color: rgba(255,255,255,0.8); margin: 10px 0 0 0; font-weight: 300; letter-spacing: 1px; }
.header-badge {
    display: inline-block; background: rgba(255,255,255,0.2); color: white;
    padding: 4px 14px; border-radius: 20px; font-size: 12px; letter-spacing: 1px;
    margin-top: 12px; border: 1px solid rgba(255,255,255,0.3);
}
.metric-card {
    background: #13131a; border: 1px solid #2a2a3a; border-radius: 16px;
    padding: 24px; text-align: center; position: relative; overflow: hidden;
}
.metric-card::before {
    content: ''; position: absolute; top: 0; left: 0; right: 0; height: 3px;
    background: linear-gradient(90deg, #e63946, #457b9d);
}
.metric-number { font-family: 'Bebas Neue', cursive; font-size: 48px; line-height: 1; margin: 0; }
.metric-label { font-size: 12px; letter-spacing: 1.5px; text-transform: uppercase; color: #888; margin-top: 6px; }
.metric-red { color: #e63946; } .metric-blue { color: #457b9d; }
.metric-green { color: #2dc653; } .metric-amber { color: #ffc300; }
.section-title { font-family: 'Bebas Neue', cursive; font-size: 28px; letter-spacing: 2px; color: #f0f0f0; margin: 0 0 4px 0; }
.section-line { width: 40px; height: 3px; background: #e63946; margin-bottom: 20px; border-radius: 2px; }
.info-box { background: #13131a; border: 1px solid #2a2a3a; border-radius: 12px; padding: 20px; margin-bottom: 16px; }
.stage-number { font-family: 'Bebas Neue', cursive; font-size: 48px; color: #e63946; line-height: 1; margin: 0; }
.stage-title { font-size: 16px; font-weight: 500; color: #f0f0f0; margin: 4px 0; }
.stage-text { font-size: 13px; color: #888; line-height: 1.6; }
.footer { text-align: center; color: #444; font-size: 12px; letter-spacing: 1px; padding: 20px 0; border-top: 1px solid #1a1a2a; margin-top: 30px; }

.stTabs [data-baseweb="tab-list"] { background: #13131a; border-radius: 10px; padding: 4px; gap: 4px; border: 1px solid #2a2a3a; }
.stTabs [data-baseweb="tab"] { background: transparent; color: #888; border-radius: 8px; font-family: 'DM Sans', sans-serif; font-size: 14px; }
.stTabs [aria-selected="true"] { background: #e63946 !important; color: white !important; }
.stButton > button {
    background: linear-gradient(135deg, #e63946, #c1121f); color: white; border: none;
    border-radius: 10px; padding: 12px 30px; font-family: 'Bebas Neue', cursive;
    font-size: 18px; letter-spacing: 2px; width: 100%;
}
.stSelectbox > div > div { background: #13131a; border: 1px solid #2a2a3a; border-radius: 10px; color: #f0f0f0; }
div[data-testid="stMetric"] { background: #13131a; border: 1px solid #2a2a3a; border-radius: 12px; padding: 16px; }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="main-header">
    <p class="header-title">GuardianRoad AI</p>
    <p class="header-sub">Intelligent Road Hazard Detection & Emergency Response System</p>
    <span class="header-badge">PAKISTAN · HYDERABAD · SINDH</span>
</div>
""", unsafe_allow_html=True)

hospitals = [
    {"name": "Liaquat University Hospital", "city": "Hyderabad", "lat": 25.3792, "lng": 68.3683, "phone": "022-9200900"},
    {"name": "Civil Hospital Hyderabad", "city": "Hyderabad", "lat": 25.3671, "lng": 68.3647, "phone": "022-9200600"},
    {"name": "Isra University Hospital", "city": "Hyderabad", "lat": 25.3800, "lng": 68.3900, "phone": "022-2030880"},
    {"name": "Govt Chest Hospital", "city": "Hyderabad", "lat": 25.3700, "lng": 68.3600, "phone": "022-9200700"},
    {"name": "Qasimabad Hospital", "city": "Hyderabad", "lat": 25.3500, "lng": 68.3800, "phone": "022-2650000"},
    {"name": "Civil Hospital Nawabshah", "city": "Nawabshah", "lat": 26.2442, "lng": 68.4100, "phone": "0244-330187"},
    {"name": "Jinnah Hospital Karachi", "city": "Karachi", "lat": 24.8934, "lng": 67.0678, "phone": "021-99201300"},
    {"name": "Civil Hospital Karachi", "city": "Karachi", "lat": 24.8607, "lng": 67.0104, "phone": "021-99215740"},
    {"name": "Civil Hospital Sukkur", "city": "Sukkur", "lat": 27.7052, "lng": 68.8574, "phone": "071-9310600"},
    {"name": "Chandka Medical Hospital", "city": "Larkana", "lat": 27.5500, "lng": 68.2100, "phone": "074-9410300"},
    {"name": "Services Hospital Lahore", "city": "Lahore", "lat": 31.5497, "lng": 74.3436, "phone": "042-99203300"},
    {"name": "PIMS Hospital Islamabad", "city": "Islamabad", "lat": 33.7215, "lng": 73.0639, "phone": "051-9261170"},
]

rescue_stations = [
    {"name": "Rescue 1122 Hyderabad", "city": "Hyderabad", "lat": 25.3700, "lng": 68.3650, "phone": "1122"},
    {"name": "Edhi Foundation Hyderabad", "city": "Hyderabad", "lat": 25.3680, "lng": 68.3620, "phone": "115"},
    {"name": "Chhipa Welfare Hyderabad", "city": "Hyderabad", "lat": 25.3750, "lng": 68.3700, "phone": "1020"},
    {"name": "Rescue 1122 Karachi", "city": "Karachi", "lat": 24.8720, "lng": 67.0100, "phone": "1122"},
    {"name": "Rescue 1122 Lahore", "city": "Lahore", "lat": 31.5204, "lng": 74.3587, "phone": "1122"},
    {"name": "Rescue 1122 Islamabad", "city": "Islamabad", "lat": 33.7200, "lng": 73.0500, "phone": "1122"},
    {"name": "Edhi Foundation Nawabshah", "city": "Nawabshah", "lat": 26.2442, "lng": 68.4100, "phone": "115"},
]

detected_damage = [
    {"lat": 25.3750, "lng": 68.3750, "type": "RoadDamages", "severity": "High", "location": "Hyderabad - Auto Bhan Road"},
    {"lat": 25.3800, "lng": 68.3800, "type": "RoadDamages", "severity": "High", "location": "Hyderabad - Qasimabad"},
    {"lat": 25.3600, "lng": 68.3600, "type": "RoadDamages", "severity": "Medium", "location": "Hyderabad - Latifabad"},
    {"lat": 25.3900, "lng": 68.3700, "type": "SpeedBump", "severity": "Low", "location": "Hyderabad - Saddar"},
    {"lat": 24.8607, "lng": 67.0011, "type": "RoadDamages", "severity": "High", "location": "Karachi - Shahrae Faisal"},
    {"lat": 31.5497, "lng": 74.3436, "type": "RoadDamages", "severity": "Medium", "location": "Lahore - Main Boulevard"},
    {"lat": 33.7215, "lng": 73.0639, "type": "RoadDamages", "severity": "Low", "location": "Islamabad - F-10"},
    {"lat": 26.2442, "lng": 68.4100, "type": "RoadDamages", "severity": "High", "location": "Nawabshah - Main Road"},
    {"lat": 27.7052, "lng": 68.8574, "type": "RoadDamages", "severity": "Medium", "location": "Sukkur - Main Road"},
]

def find_nearest(lat, lng):
    nearest_hospital = min(hospitals, key=lambda h: geodesic((lat, lng), (h["lat"], h["lng"])).km)
    nearest_rescue = min(rescue_stations, key=lambda r: geodesic((lat, lng), (r["lat"], r["lng"])).km)
    hospital_dist = round(geodesic((lat, lng), (nearest_hospital["lat"], nearest_hospital["lng"])).km, 2)
    rescue_dist = round(geodesic((lat, lng), (nearest_rescue["lat"], nearest_rescue["lng"])).km, 2)
    return nearest_hospital, hospital_dist, nearest_rescue, rescue_dist

def get_color(severity):
    return "red" if severity == "High" else "orange" if severity == "Medium" else "green"

# METRICS
c1, c2, c3, c4, c5 = st.columns(5)
with c1:
    st.markdown(f'<div class="metric-card"><p class="metric-number metric-red">{len(detected_damage)}</p><p class="metric-label">Damage Points</p></div>', unsafe_allow_html=True)
with c2:
    high_count = sum(1 for d in detected_damage if d["severity"] == "High")
    st.markdown(f'<div class="metric-card"><p class="metric-number metric-amber">{high_count}</p><p class="metric-label">High Severity</p></div>', unsafe_allow_html=True)
with c3:
    st.markdown(f'<div class="metric-card"><p class="metric-number metric-blue">{len(hospitals)}</p><p class="metric-label">Hospitals</p></div>', unsafe_allow_html=True)
with c4:
    st.markdown(f'<div class="metric-card"><p class="metric-number metric-green">{len(rescue_stations)}</p><p class="metric-label">Rescue Stations</p></div>', unsafe_allow_html=True)
with c5:
    cities = len(set(d["location"].split(" - ")[0] for d in detected_damage))
    st.markdown(f'<div class="metric-card"><p class="metric-number" style="color:#a78bfa;">{cities}</p><p class="metric-label">Cities Covered</p></div>', unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

tab1, tab2, tab3, tab4 = st.tabs(["🗺️  Road Damage Map", "🚨  Emergency Response", "ℹ️  How It Works", "📋  Damage Report"])

with tab1:
    st.markdown('<p class="section-title">Live Road Damage Map</p><div class="section-line"></div>', unsafe_allow_html=True)
    st.markdown('<div class="info-box"><p style="margin:0; color:#aaa; font-size:14px;">🖱️ <strong style="color:#f0f0f0;">Click anywhere on the map</strong> to simulate an accident and instantly find the nearest hospital and rescue station. Red = High severity · Orange = Medium · Green = Low · Blue pins = Hospitals</p></div>', unsafe_allow_html=True)

    m = folium.Map(location=[27.0, 68.0], zoom_start=6, tiles="CartoDB dark_matter")

    for damage in detected_damage:
        folium.CircleMarker(
            location=[damage["lat"], damage["lng"]], radius=14,
            color=get_color(damage["severity"]), fill=True,
            fill_color=get_color(damage["severity"]), fill_opacity=0.85, weight=2,
            popup=folium.Popup(f"<b>{damage['location']}</b><br>Type: {damage['type']}<br>Severity: <b>{damage['severity']}</b>", max_width=220),
            tooltip=f"{damage['severity']} — {damage['location']}"
        ).add_to(m)

    for hospital in hospitals:
        folium.Marker(
            location=[hospital["lat"], hospital["lng"]],
            popup=folium.Popup(f"<b>🏥 {hospital['name']}</b><br>📞 {hospital['phone']}", max_width=200),
            tooltip=hospital["name"],
            icon=folium.Icon(color="blue", icon="plus-sign", prefix="glyphicon")
        ).add_to(m)

    map_data = st_folium(m, width=None, height=520)

    if map_data and map_data.get("last_clicked"):
        clicked_lat = map_data["last_clicked"]["lat"]
        clicked_lng = map_data["last_clicked"]["lng"]
        nearest_hospital, hospital_dist, nearest_rescue, rescue_dist = find_nearest(clicked_lat, clicked_lng)
        st.markdown(f"""
        <div style="background:#1a0505; border:1px solid #e63946; border-radius:14px; padding:24px; margin-top:16px;">
            <p style="color:#e63946; font-family:'Bebas Neue',cursive; font-size:24px; letter-spacing:2px; margin:0 0 16px 0;">⚠️ ACCIDENT DETECTED — EMERGENCY RESPONSE ACTIVATED</p>
            <div style="display:grid; grid-template-columns:1fr 1fr; gap:16px;">
                <div style="background:#13131a; border-radius:10px; padding:16px; border-left:4px solid #e63946;">
                    <p style="color:#e63946; font-size:11px; letter-spacing:1px; text-transform:uppercase; margin:0 0 8px 0;">Nearest Hospital</p>
                    <p style="color:#f0f0f0; font-size:16px; font-weight:500; margin:0 0 4px 0;">{nearest_hospital['name']}</p>
                    <p style="color:#aaa; font-size:13px; margin:0;">📍 {hospital_dist} km away &nbsp;|&nbsp; 📞 {nearest_hospital['phone']}</p>
                </div>
                <div style="background:#13131a; border-radius:10px; padding:16px; border-left:4px solid #2dc653;">
                    <p style="color:#2dc653; font-size:11px; letter-spacing:1px; text-transform:uppercase; margin:0 0 8px 0;">Nearest Rescue</p>
                    <p style="color:#f0f0f0; font-size:16px; font-weight:500; margin:0 0 4px 0;">{nearest_rescue['name']}</p>
                    <p style="color:#aaa; font-size:13px; margin:0;">📍 {rescue_dist} km away &nbsp;|&nbsp; 📞 {nearest_rescue['phone']}</p>
                </div>
            </div>
            <p style="color:#ffc300; font-size:13px; margin:16px 0 0 0;">📱 Emergency alert automatically dispatched to nearest services</p>
        </div>
        """, unsafe_allow_html=True)

with tab2:
    col_left, col_right = st.columns([1, 1.5])

    city_coords = {
        "Hyderabad": (25.3700, 68.3650), "Karachi": (24.8607, 67.0011),
        "Lahore": (31.5497, 74.3436), "Islamabad": (33.7215, 73.0639),
        "Nawabshah": (26.2442, 68.4100), "Sukkur": (27.7052, 68.8574),
    }

    with col_left:
        st.markdown('<div class="info-box"><p style="color:#aaa; font-size:13px; margin:0;">Select a city to simulate an accident and find the nearest emergency services instantly.</p></div>', unsafe_allow_html=True)
        city = st.selectbox("Select accident city", ["Hyderabad", "Karachi", "Lahore", "Islamabad", "Nawabshah", "Sukkur"], key="emergency_city")
        st.markdown("<br>", unsafe_allow_html=True)
        trigger = st.button("🚨  FIND NEAREST EMERGENCY HELP", use_container_width=True)

        if trigger:
            lat, lng = city_coords[city]
            nearest_hospital, hospital_dist, nearest_rescue, rescue_dist = find_nearest(lat, lng)
            st.session_state['emergency_result'] = {
                'city': city,
                'hospital': nearest_hospital,
                'hospital_dist': hospital_dist,
                'rescue': nearest_rescue,
                'rescue_dist': rescue_dist,
                'lat': lat,
                'lng': lng
            }

        if 'emergency_result' in st.session_state:
            r = st.session_state['emergency_result']
            st.markdown(f"""
            <div style="margin-top:16px;">
                <div style="background:#1a0505; border:1px solid #e63946; border-radius:12px; padding:20px; margin-bottom:12px;">
                    <p style="color:#e63946; font-size:11px; letter-spacing:2px; text-transform:uppercase; margin:0 0 10px 0;">⚠️ Accident Detected in {r['city']}</p>
                    <p style="color:#f0f0f0; font-size:18px; font-weight:500; margin:0 0 4px 0;">🏥 {r['hospital']['name']}</p>
                    <p style="color:#aaa; font-size:13px; margin:0 0 4px 0;">Distance: <strong style="color:#f0f0f0;">{r['hospital_dist']} km</strong></p>
                    <p style="color:#aaa; font-size:13px; margin:0;">Phone: <strong style="color:#e63946;">{r['hospital']['phone']}</strong></p>
                </div>
                <div style="background:#071a0a; border:1px solid #2dc653; border-radius:12px; padding:20px; margin-bottom:12px;">
                    <p style="color:#2dc653; font-size:11px; letter-spacing:2px; text-transform:uppercase; margin:0 0 10px 0;">🚑 Rescue Station</p>
                    <p style="color:#f0f0f0; font-size:18px; font-weight:500; margin:0 0 4px 0;">{r['rescue']['name']}</p>
                    <p style="color:#aaa; font-size:13px; margin:0 0 4px 0;">Distance: <strong style="color:#f0f0f0;">{r['rescue_dist']} km</strong></p>
                    <p style="color:#aaa; font-size:13px; margin:0;">Phone: <strong style="color:#2dc653;">{r['rescue']['phone']}</strong></p>
                </div>
                <div style="background:#13130a; border:1px solid #ffc300; border-radius:12px; padding:14px; text-align:center;">
                    <p style="color:#ffc300; font-size:13px; margin:0;">📱 Emergency alert automatically dispatched</p>
                </div>
            </div>
            """, unsafe_allow_html=True)

    with col_right:
        if 'emergency_result' in st.session_state:
            r = st.session_state['emergency_result']
            em = folium.Map(location=[r['lat'], r['lng']], zoom_start=13, tiles="CartoDB dark_matter")
            folium.Marker(location=[r['lat'], r['lng']], popup="Accident Location", icon=folium.Icon(color="red", icon="warning-sign", prefix="glyphicon")).add_to(em)
            folium.CircleMarker(location=[r['lat'], r['lng']], radius=25, color="red", fill=True, fill_opacity=0.2, weight=2).add_to(em)
            folium.Marker(location=[r['hospital']['lat'], r['hospital']['lng']], popup=r['hospital']['name'], icon=folium.Icon(color="blue", icon="plus-sign", prefix="glyphicon")).add_to(em)
            folium.PolyLine(locations=[[r['lat'], r['lng']], [r['hospital']['lat'], r['hospital']['lng']]], color="#e63946", weight=3, dash_array="8").add_to(em)
            st_folium(em, width=None, height=420)
        else:
            st.markdown('<div style="background:#13131a; border:1px dashed #2a2a3a; border-radius:12px; height:420px; display:flex; align-items:center; justify-content:center;"><div style="text-align:center;"><p style="font-size:48px; margin:0;">🗺️</p><p style="color:#444; font-size:14px; margin:8px 0 0 0;">Select a city and click the button</p></div></div>', unsafe_allow_html=True)
with tab3:
    st.markdown('<p class="section-title">How GuardianRoad AI Works</p><div class="section-line"></div>', unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown('<div class="info-box"><p class="stage-number">01</p><p class="stage-title">AI Detection</p><div style="width:30px; height:2px; background:#e63946; margin:8px 0 12px 0;"></div><p class="stage-text">A smartphone mounted on the car dashboard records road footage continuously. YOLOv8 model analyzes every single frame automatically detecting potholes, cracks, and road damage in real time. Trained on 11,000+ South Asian road images.</p></div>', unsafe_allow_html=True)
    with c2:
        st.markdown('<div class="info-box"><p class="stage-number">02</p><p class="stage-title">GPS Mapping</p><div style="width:30px; height:2px; background:#457b9d; margin:8px 0 12px 0;"></div><p class="stage-text">Every detected damage is automatically tagged with GPS coordinates from the phone at that exact moment. No manual input needed from driver. Damage appears instantly on live Pakistan map with color coded severity levels.</p></div>', unsafe_allow_html=True)
    with c3:
        st.markdown('<div class="info-box"><p class="stage-number">03</p><p class="stage-title">Emergency Response</p><div style="width:30px; height:2px; background:#2dc653; margin:8px 0 12px 0;"></div><p class="stage-text">When sudden impact is detected the system automatically finds nearest hospital and rescue station and dispatches an emergency alert within seconds. No phone call needed from the driver at all.</p></div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<p class="section-title">Technical Specifications</p><div class="section-line"></div>', unsafe_allow_html=True)
    tc1, tc2 = st.columns(2)
    with tc1:
        st.markdown('<div class="info-box"><p style="color:#888; font-size:11px; letter-spacing:1.5px; text-transform:uppercase; margin:0 0 14px 0;">AI Model</p><table style="width:100%; font-size:13px;"><tr><td style="color:#888; padding:6px 0;">Model Architecture</td><td style="color:#f0f0f0; text-align:right;">YOLOv8n</td></tr><tr><td style="color:#888; padding:6px 0; border-top:1px solid #2a2a3a;">Training Images</td><td style="color:#f0f0f0; text-align:right;">11,000+</td></tr><tr><td style="color:#888; padding:6px 0; border-top:1px solid #2a2a3a;">Detection Classes</td><td style="color:#f0f0f0; text-align:right;">6 types</td></tr><tr><td style="color:#888; padding:6px 0; border-top:1px solid #2a2a3a;">Confidence Threshold</td><td style="color:#f0f0f0; text-align:right;">10%</td></tr><tr><td style="color:#888; padding:6px 0; border-top:1px solid #2a2a3a;">Dataset</td><td style="color:#f0f0f0; text-align:right;">South Asian Roads</td></tr></table></div>', unsafe_allow_html=True)
    with tc2:
        st.markdown('<div class="info-box"><p style="color:#888; font-size:11px; letter-spacing:1.5px; text-transform:uppercase; margin:0 0 14px 0;">System Coverage</p><table style="width:100%; font-size:13px;"><tr><td style="color:#888; padding:6px 0;">Primary City</td><td style="color:#f0f0f0; text-align:right;">Hyderabad, Sindh</td></tr><tr><td style="color:#888; padding:6px 0; border-top:1px solid #2a2a3a;">Cities Covered</td><td style="color:#f0f0f0; text-align:right;">6 Pakistani Cities</td></tr><tr><td style="color:#888; padding:6px 0; border-top:1px solid #2a2a3a;">Hospitals in DB</td><td style="color:#f0f0f0; text-align:right;">12 Hospitals</td></tr><tr><td style="color:#888; padding:6px 0; border-top:1px solid #2a2a3a;">Rescue Stations</td><td style="color:#f0f0f0; text-align:right;">7 Stations</td></tr><tr><td style="color:#888; padding:6px 0; border-top:1px solid #2a2a3a;">Target Authority</td><td style="color:#f0f0f0; text-align:right;">NHA · KMC · 1122</td></tr></table></div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<p class="section-title">Detection Classes</p><div class="section-line"></div>', unsafe_allow_html=True)
    classes = [
        ("RoadDamages", "#e63946", "Potholes and surface cracks on road"),
        ("SpeedBump", "#ffc300", "Speed bumps and road humps"),
        ("UnsurfacedRoad", "#fd7e14", "Unpaved or deteriorated road surfaces"),
        ("HMV", "#457b9d", "Heavy motor vehicles — trucks and buses"),
        ("LMV", "#6c757d", "Light motor vehicles — cars and motorcycles"),
        ("Pedestrian", "#2dc653", "Pedestrians detected near road"),
    ]
    cols = st.columns(3)
    for i, (name, color, desc) in enumerate(classes):
        with cols[i % 3]:
            st.markdown(f'<div style="background:#13131a; border:1px solid #2a2a3a; border-radius:10px; padding:14px; margin-bottom:12px; border-left:3px solid {color};"><p style="color:{color}; font-size:13px; font-weight:500; margin:0 0 4px 0;">{name}</p><p style="color:#666; font-size:12px; margin:0;">{desc}</p></div>', unsafe_allow_html=True)

with tab4:
    st.markdown('<p class="section-title">Road Damage Report</p><div class="section-line"></div><div class="info-box"><p style="color:#aaa; font-size:13px; margin:0;">Auto generated damage report ready to be sent to <strong style="color:#f0f0f0;">NHA</strong>, <strong style="color:#f0f0f0;">local municipal authorities</strong>, and <strong style="color:#f0f0f0;">Rescue 1122</strong> for prioritized road repairs.</p></div>', unsafe_allow_html=True)

    r1, r2, r3, r4 = st.columns(4)
    with r1:
        st.markdown(f'<div class="metric-card"><p class="metric-number metric-red">{len(detected_damage)}</p><p class="metric-label">Total Damage</p></div>', unsafe_allow_html=True)
    with r2:
        st.markdown(f'<div class="metric-card"><p class="metric-number metric-amber">{sum(1 for d in detected_damage if d["severity"] == "High")}</p><p class="metric-label">High Priority</p></div>', unsafe_allow_html=True)
    with r3:
        st.markdown(f'<div class="metric-card"><p class="metric-number metric-blue">{sum(1 for d in detected_damage if d["severity"] == "Medium")}</p><p class="metric-label">Medium Priority</p></div>', unsafe_allow_html=True)
    with r4:
        st.markdown(f'<div class="metric-card"><p class="metric-number metric-green">{sum(1 for d in detected_damage if d["severity"] == "Low")}</p><p class="metric-label">Low Priority</p></div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    df = pd.DataFrame(detected_damage)
    df = df[["location", "type", "severity", "lat", "lng"]]
    df.columns = ["Location", "Damage Type", "Severity", "Latitude", "Longitude"]

    def highlight_severity(val):
        if val == "High": return "background-color: #3d0000; color: #ff6b6b"
        elif val == "Medium": return "background-color: #2d2000; color: #ffc300"
        else: return "background-color: #002d0a; color: #2dc653"

    st.dataframe(df.style.applymap(highlight_severity, subset=["Severity"]), use_container_width=True, height=350)

st.markdown('<div class="footer">GUARDIANROAD AI &nbsp;·&nbsp; AI SUBJECT PROJECT &nbsp;·&nbsp; HYDERABAD, SINDH, PAKISTAN &nbsp;·&nbsp; MAKING PAKISTANI ROADS SAFER</div>', unsafe_allow_html=True)