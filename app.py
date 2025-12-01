import streamlit as st
import plotly.graph_objects as go

# =============================================================================
# EMERALD GREEN POWER - Exeter Air Quality Dashboard
# =============================================================================

# Page configuration
st.set_page_config(
    page_title="Exeter Air Quality | Emerald Green Power",
    page_icon="Logo_EGP.png",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Brand colors from EGP Brand Guidelines
PRIMARY_GREEN = "#1fd11a"
LIGHT_BLUE = "#86d5f8"
DARK_NAVY = "#102c3d"
SECONDARY_GREEN = "#257b00"

# Sensor colors
SENSOR_COLORS = {
    "AQ100": "#d62728",  # Red
    "AQ71": "#2ca02c",   # Green
    "AQ57": "#1f77b4"    # Blue
}

# Custom CSS for EGP branding
st.markdown(f"""
    <style>
    /* Main background */
    .stApp {{
        background-color: {DARK_NAVY};
    }}
    
    /* Main content area */
    .main .block-container {{
        padding-top: 2rem;
        padding-bottom: 2rem;
    }}
    
    /* Headers */
    h1, h2, h3 {{
        color: {PRIMARY_GREEN} !important;
        font-family: 'Hind', sans-serif;
    }}
    
    /* Regular text */
    p, span, div {{
        color: white !important;
    }}
    
    /* Section headers styling */
    .section-header {{
        color: {PRIMARY_GREEN};
        font-size: 2rem;
        font-weight: bold;
        margin-bottom: 1rem;
        padding-left: 10px;
        border-left: 5px solid {PRIMARY_GREEN};
    }}
    
    /* Key insights box */
    .insight-box {{
        background-color: rgba(31, 209, 26, 0.1);
        border: 2px solid {PRIMARY_GREEN};
        border-radius: 10px;
        padding: 20px;
        margin: 10px 0;
    }}
    
    .insight-box h4 {{
        color: {PRIMARY_GREEN} !important;
        margin-bottom: 10px;
    }}
    
    .insight-box ul {{
        color: white;
        margin-left: 20px;
    }}
    
    .insight-box li {{
        color: white !important;
        margin-bottom: 5px;
    }}
    
    /* Sensor legend box - UPDATED for bigger text */
    .sensor-box {{
        background-color: rgba(134, 213, 248, 0.1);
        border: 2px solid {LIGHT_BLUE};
        border-radius: 15px;
        padding: 25px 30px;
        margin: 15px 0;
    }}
    
    .sensor-legend {{
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 50px;
        flex-wrap: wrap;
        color: white;
        font-size: 1.4rem;
    }}
    
    .sensor-item {{
        display: flex;
        align-items: center;
        gap: 12px;
    }}
    
    .sensor-dot {{
        display: inline-block;
        width: 20px;
        height: 20px;
        border-radius: 50%;
        flex-shrink: 0;
    }}
    
    .sensor-aq100 {{ background-color: #d62728; }}
    .sensor-aq71 {{ background-color: #2ca02c; }}
    .sensor-aq57 {{ background-color: #1f77b4; }}
    
    .sensor-name {{
        font-weight: bold;
        font-size: 1.5rem;
    }}
    
    .sensor-location {{
        color: {LIGHT_BLUE} !important;
        font-size: 1.2rem;
    }}
    
    /* Divider */
    .green-divider {{
        height: 3px;
        background: linear-gradient(90deg, {PRIMARY_GREEN}, {LIGHT_BLUE});
        margin: 30px 0;
        border-radius: 2px;
    }}
    
    /* Image container */
    .plot-container {{
        background-color: white;
        border-radius: 10px;
        padding: 10px;
        margin: 10px 0;
    }}
    
    /* Footer */
    .footer {{
        text-align: center;
        color: {LIGHT_BLUE};
        padding: 20px;
        margin-top: 30px;
    }}
    
    /* Hide Streamlit branding */
    #MainMenu {{visibility: hidden;}}
    footer {{visibility: hidden;}}
    
    /* Correlation scale table */
    .correlation-table {{
        background-color: rgba(255, 255, 255, 0.05);
        border-radius: 5px;
        padding: 10px;
    }}
    
    .correlation-table table {{
        width: 100%;
        border-collapse: collapse;
    }}
    
    .correlation-table th {{
        background-color: {PRIMARY_GREEN};
        color: white !important;
        padding: 8px;
        text-align: center;
    }}
    
    .correlation-table td {{
        padding: 8px;
        text-align: center;
        border-bottom: 1px solid rgba(255,255,255,0.1);
    }}
    
    /* Metric cards */
    .metric-card {{
        background-color: rgba(255,255,255,0.05);
        border-radius: 12px;
        padding: 20px;
        text-align: center;
        border-left: 4px solid;
        margin: 10px 0;
    }}
    
    .metric-card.aq100 {{ border-left-color: #d62728; }}
    .metric-card.aq71 {{ border-left-color: #2ca02c; }}
    .metric-card.aq57 {{ border-left-color: #1f77b4; }}
    
    .metric-value {{
        font-size: 2rem;
        font-weight: bold;
        color: {PRIMARY_GREEN} !important;
    }}
    
    .metric-label {{
        font-size: 1rem;
        color: {LIGHT_BLUE} !important;
        margin-top: 5px;
    }}
    
    .metric-sublabel {{
        font-size: 0.85rem;
        color: rgba(255,255,255,0.7) !important;
    }}
    </style>
""", unsafe_allow_html=True)

# =============================================================================
# HEADER WITH LOGO
# =============================================================================
col_logo, col_title = st.columns([1, 4])

with col_logo:
    st.image("Logo_EGP.png", width=150)

with col_title:
    st.markdown(f"""
        <h1 style='color: white !important; font-size: 3rem; margin-bottom: 0;'>
            Exeter Air Quality
        </h1>
        <p style='color: {LIGHT_BLUE} !important; font-size: 1.2rem;'>
            IoT Sensor Analysis | Heavitree Corridor Monitoring Project
        </p>
    """, unsafe_allow_html=True)

st.markdown('<div class="green-divider"></div>', unsafe_allow_html=True)

# =============================================================================
# SENSORS LEGEND - IMPROVED DESIGN
# =============================================================================
st.markdown(f"""
    <div class="sensor-box">
        <div class="sensor-legend">
            <div class="sensor-item">
                <span class="sensor-dot sensor-aq100"></span>
                <div>
                    <span class="sensor-name">AQ100</span>
                    <span class="sensor-location"> — Hospital</span>
                </div>
            </div>
            <div class="sensor-item">
                <span class="sensor-dot sensor-aq71"></span>
                <div>
                    <span class="sensor-name">AQ71</span>
                    <span class="sensor-location"> — Green Area</span>
                </div>
            </div>
            <div class="sensor-item">
                <span class="sensor-dot sensor-aq57"></span>
                <div>
                    <span class="sensor-name">AQ57</span>
                    <span class="sensor-location"> — Fore Street</span>
                </div>
            </div>
        </div>
    </div>
""", unsafe_allow_html=True)

# =============================================================================
# SENSOR LOCATIONS MAP
# =============================================================================
st.markdown('<div class="green-divider"></div>', unsafe_allow_html=True)
st.markdown('<p class="section-header">Sensor Locations in Exeter</p>', unsafe_allow_html=True)

# Sensor location data based on DEFRA Q2 Report
sensors = {
    "AQ100": {
        "name": "AQ100 - Hospital",
        "lat": 50.7202912,
        "lon": -3.5215316,
        "description": "Near Royal Albert Memorial Museum. Co-located with AURN monitor for calibration.",
        "type": "Urban Institutional",
        "color": "#d62728"
    },
    "AQ71": {
        "name": "AQ71 - Green Area",
        "lat": 50.7235379,
        "lon": -3.4964176,
        "description": "Heavitree Pleasure Grounds. Clean baseline reference in green space.",
        "type": "Green Space",
        "color": "#2ca02c"
    },
    "AQ57": {
        "name": "AQ57 - Fore Street",
        "lat": 50.7178,
        "lon": -3.4920,
        "description": "East Wonford Hill. Busy commercial area with full weather station.",
        "type": "Commercial",
        "color": "#1f77b4"
    }
}

# Create the map
fig = go.Figure()

# Add clean markers (no labels on the map, details in hover)
for sensor_id, data in sensors.items():
    fig.add_trace(go.Scattermapbox(
        lat=[data["lat"]],
        lon=[data["lon"]],
        mode="markers",
        marker=dict(
            size=20,
            color=data["color"],
            opacity=0.9
        ),
        name=sensor_id,
        hovertemplate=(
            f"<b>{data['name']}</b><br>"
            f"Type: {data['type']}<br>"
            f"{data['description']}<extra></extra>"
        )
    ))

# Update map layout
fig.update_layout(
    mapbox=dict(
        style="carto-positron",
        center=dict(lat=50.7215, lon=-3.5100),
        zoom=12.9
    ),
    showlegend=False,
    margin=dict(l=0, r=0, t=0, b=0),
    height=500,
    paper_bgcolor="white",
    plot_bgcolor="white"
)

col1, col2 = st.columns([2, 1])

with col1:
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

with col2:
    st.markdown(f"""
        <div class="insight-box">
            <h4>Where Are The Sensors?</h4>
            <ul>
                <li><strong style="color: #d62728;">AQ100</strong> — Next to the bus stop by Wonford House Hospital.</li>
                <li><strong style="color: #2ca02c;">AQ71</strong> — Heavitree park. Our "clean air" baseline.</li>
                <li><strong style="color: #1f77b4;">AQ57</strong> — Busy street in East Wonford. Highest pollution readings.</li>
            </ul>
        </div>
    """, unsafe_allow_html=True)

# =============================================================================
# KEY METRICS SECTION
# =============================================================================
st.markdown('<div class="green-divider"></div>', unsafe_allow_html=True)
st.markdown('<p class="section-header">Sensor Overview: 6 Months of Data</p>', unsafe_allow_html=True)

# Create 3 columns for each sensor's metrics
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(f"""
        <div class="metric-card aq100">
            <div style="color: #d62728 !important; font-size: 1.3rem; font-weight: bold; margin-bottom: 15px;">AQ100 — Hospital</div>
            <div class="metric-value">4,013</div>
            <div class="metric-label">Measurements</div>
            <div class="metric-sublabel">Jan 1 - Jun 28, 2025</div>
            <hr style="border-color: rgba(255,255,255,0.1); margin: 15px 0;">
            <div style="text-align: left; padding: 0 10px;">
                <p style="margin: 8px 0;"><strong>CO₂:</strong> 473 ppm avg</p>
                <p style="margin: 8px 0;"><strong>NO₂:</strong> 29.4 µg/m³</p>
                <p style="margin: 8px 0;"><strong>PM2.5:</strong> 3.9 µg/m³</p>
                <p style="margin: 8px 0;"><strong>Sound:</strong> 53.4 dBA</p>
            </div>
        </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
        <div class="metric-card aq71">
            <div style="color: #2ca02c !important; font-size: 1.3rem; font-weight: bold; margin-bottom: 15px;">AQ71 — Green Area</div>
            <div class="metric-value">4,062</div>
            <div class="metric-label">Measurements</div>
            <div class="metric-sublabel">Jan 1 - Jun 30, 2025</div>
            <hr style="border-color: rgba(255,255,255,0.1); margin: 15px 0;">
            <div style="text-align: left; padding: 0 10px;">
                <p style="margin: 8px 0;"><strong>CO₂:</strong> 468 ppm avg <span style="color: #2ca02c;">★ Lowest</span></p>
                <p style="margin: 8px 0;"><strong>NO₂:</strong> 26.6 µg/m³ <span style="color: #2ca02c;">★ Cleanest</span></p>
                <p style="margin: 8px 0;"><strong>PM2.5:</strong> 3.8 µg/m³ <span style="color: #2ca02c;">★ Best</span></p>
                <p style="margin: 8px 0;"><strong>Sound:</strong> 52.8 dBA <span style="color: #2ca02c;">★ Quietest</span></p>
            </div>
        </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
        <div class="metric-card aq57">
            <div style="color: #1f77b4 !important; font-size: 1.3rem; font-weight: bold; margin-bottom: 15px;">AQ57 — Fore Street</div>
            <div class="metric-value">3,945</div>
            <div class="metric-label">Measurements</div>
            <div class="metric-sublabel">Jan 1 - Jun 29, 2025</div>
            <hr style="border-color: rgba(255,255,255,0.1); margin: 15px 0;">
            <div style="text-align: left; padding: 0 10px;">
                <p style="margin: 8px 0;"><strong>CO₂:</strong> 496 ppm avg <span style="color: #ff6b6b;">⚠ Highest</span></p>
                <p style="margin: 8px 0;"><strong>NO₂:</strong> 40.9 µg/m³ <span style="color: #ff6b6b;">⚠ Near limit</span></p>
                <p style="margin: 8px 0;"><strong>PM2.5:</strong> 4.1 µg/m³</p>
                <p style="margin: 8px 0;"><strong>Sound:</strong> 56.0 dBA <span style="color: #ff6b6b;">⚠ Loudest</span></p>
            </div>
        </div>
    """, unsafe_allow_html=True)

st.markdown(f"""
    <p style='text-align: center; color: {LIGHT_BLUE} !important; font-size: 1.1rem; margin-top: 20px;'>
        <strong>12,020 total measurements</strong> from 3 sensors
    </p>
""", unsafe_allow_html=True)

# =============================================================================
# SECTION: Average Pollution Levels by Day of the Week
# =============================================================================
st.markdown('<div class="green-divider"></div>', unsafe_allow_html=True)
st.markdown('<p class="section-header">Average Pollution Levels by Day of the Week</p>', unsafe_allow_html=True)

col1, col2 = st.columns([3, 1])

with col1:
    st.image("pollution_day_of_week.png", use_column_width=True)

with col2:
    st.markdown(f"""
        <div class="insight-box">
            <h4>💡 Key Insights</h4>
            <ul>
                <li>AQ57 (Fore Street) shows highest pollution across all days</li>
                <li>Minimal variation between weekdays and weekends</li>
                <li>Green area (AQ71) consistently lowest</li>
            </ul>
        </div>
    """, unsafe_allow_html=True)

# =============================================================================
# SECTION: Rush-Hour Effects on Air Quality
# =============================================================================
st.markdown('<div class="green-divider"></div>', unsafe_allow_html=True)
st.markdown('<p class="section-header">Rush-Hour Effects on Air Quality</p>', unsafe_allow_html=True)

col1, col2 = st.columns([3, 1])

with col1:
    st.image("pollution_by_hour.png", use_column_width=True)

with col2:
    st.markdown(f"""
        <div class="insight-box">
            <h4>💡 Key Insights</h4>
            <ul>
                <li>Two daily peaks: <strong>7–10 AM</strong> and <strong>5–7 PM</strong></li>
                <li>Traffic drives spikes in NO/NO₂/PM/CO₂</li>
                <li>AQ100 > AQ71 across most pollutants</li>
            </ul>
        </div>
    """, unsafe_allow_html=True)

# =============================================================================
# SECTION: Hourly PM Patterns by Size
# =============================================================================
st.markdown('<div class="green-divider"></div>', unsafe_allow_html=True)
st.markdown('<p class="section-header">Hourly PM Patterns by Particle Size</p>', unsafe_allow_html=True)

col1, col2 = st.columns([3, 1])

with col1:
    st.image("hourly_pm_by_size_horizontal.png", use_column_width=True)

with col2:
    st.markdown(f"""
        <div class="insight-box">
            <h4>💡 What's PM?</h4>
            <ul>
                <li><strong>PM1:</strong> Tiniest particles (combustion)</li>
                <li><strong>PM2.5:</strong> Fine particles (health concern)</li>
                <li><strong>PM10:</strong> Larger particles (dust, pollen)</li>
                <li>All sensors show similar patterns across sizes</li>
            </ul>
        </div>
    """, unsafe_allow_html=True)

# =============================================================================
# SECTION: PM vs Sound Relationship
# =============================================================================
st.markdown('<div class="green-divider"></div>', unsafe_allow_html=True)
st.markdown('<p class="section-header">PM Levels vs Noise Throughout the Day</p>', unsafe_allow_html=True)

col1, col2 = st.columns([3, 1])

with col1:
    st.image("hourly_pm_vs_sound_by_sensor.png", use_column_width=True)

with col2:
    st.markdown(f"""
        <div class="insight-box">
            <h4>💡 Key Insights</h4>
            <ul>
                <li>Sound (red line) peaks during rush hours</li>
                <li>PM10 (purple) tracks noise fairly well</li>
                <li>AQ57 shows clearest traffic-pollution link</li>
                <li>Quieter at night = cleaner air</li>
            </ul>
        </div>
    """, unsafe_allow_html=True)

# =============================================================================
# SECTION: Six-Month Daily Trends
# =============================================================================
st.markdown('<div class="green-divider"></div>', unsafe_allow_html=True)
st.markdown('<p class="section-header">Daily Trends Over 6 Months</p>', unsafe_allow_html=True)

col1, col2 = st.columns([3, 1])

with col1:
    st.image("6_months.png", use_column_width=True)

with col2:
    st.markdown(f"""
        <div class="insight-box">
            <h4>💡 Key Insights</h4>
            <ul>
                <li>Six months: January - June 2025</li>
                <li>AQ57 consistently highest</li>
                <li>Weather affects daily readings</li>
                <li>Spring shows improving trends</li>
            </ul>
        </div>
    """, unsafe_allow_html=True)

# =============================================================================
# SECTION: Weekday vs Weekend Patterns
# =============================================================================
st.markdown('<div class="green-divider"></div>', unsafe_allow_html=True)
st.markdown('<p class="section-header">Weekday vs Weekend Comparison</p>', unsafe_allow_html=True)

col1, col2 = st.columns([3, 1])

with col1:
    st.image("pollution_weekday_vs_weekend.png", use_column_width=True)

with col2:
    st.markdown(f"""
        <div class="insight-box">
            <h4>💡 Key Insights</h4>
            <ul>
                <li>Minimal difference (&lt;2%)</li>
                <li>Rush hour timing matters more than day type</li>
                <li>Residential areas show steady patterns</li>
            </ul>
        </div>
    """, unsafe_allow_html=True)

# =============================================================================
# SECTION: Weather Impact on PM (AQ57)
# =============================================================================
st.markdown('<div class="green-divider"></div>', unsafe_allow_html=True)
st.markdown('<p class="section-header">How Weather Affects Particulate Matter (AQ57)</p>', unsafe_allow_html=True)

col1, col2 = st.columns([3, 1])

with col1:
    st.image("aq57_pm_temp_humidity_hourly.png", use_column_width=True)

with col2:
    st.markdown(f"""
        <div class="insight-box">
            <h4>💡 Key Insights</h4>
            <ul>
                <li><strong>Temperature</strong> (orange) rises midday, drops at night</li>
                <li><strong>Humidity</strong> (purple) opposite pattern</li>
                <li>PM levels vary with weather conditions</li>
                <li>Only AQ57 has full weather station</li>
            </ul>
        </div>
    """, unsafe_allow_html=True)

# =============================================================================
# SECTION: Hospital Sensor - Weekday vs Weekend
# =============================================================================
st.markdown('<div class="green-divider"></div>', unsafe_allow_html=True)
st.markdown('<p class="section-header">Hospital Sensor: Weekday vs Weekend</p>', unsafe_allow_html=True)

col1, col2 = st.columns([3, 1])

with col1:
    st.image("hospital_sensor_weekday_vs_weekend.png", use_column_width=True)

with col2:
    st.markdown(f"""
        <div class="insight-box">
            <h4>💡 Key Insights</h4>
            <ul>
                <li>Loudest hour: 17:00 (59.0 dBA)</li>
                <li>Most polluted hour: 17:00</li>
                <li>Noise and NO₂ rise together</li>
                <li>Same peak timing for sound and pollution</li>
            </ul>
        </div>
    """, unsafe_allow_html=True)

# =============================================================================
# SECTION: Correlation Across All Sensors
# =============================================================================
st.markdown('<div class="green-divider"></div>', unsafe_allow_html=True)
st.markdown('<p class="section-header">How Pollutants Relate to Each Other</p>', unsafe_allow_html=True)

# Give the heatmaps the full width, then stack the explainer below
st.image("correlations_by_sensor.png", use_column_width=True)

info_col, legend_col = st.columns([2, 1])

with info_col:
    st.markdown(f"""
        <div class="insight-box">
            <h4>💡 Reading the Heatmaps</h4>
            <ul>
                <li><strong>Green = strong link</strong> (they rise and fall together)</li>
                <li><strong>Dark = weak link</strong> (unrelated)</li>
                <li>CO₂, NO, NO₂ strongly connected (all from traffic)</li>
                <li>PM particles have their own pattern</li>
            </ul>
        </div>
    """, unsafe_allow_html=True)

with legend_col:
    st.markdown(f"""
        <div class="correlation-table" style="margin-top: 0;">
            <table>
                <tr>
                    <th>Value</th>
                    <th>Meaning</th>
                </tr>
                <tr>
                    <td>0.8 - 1.0</td>
                    <td>Very Strong</td>
                </tr>
                <tr>
                    <td>0.6 - 0.8</td>
                    <td>Strong</td>
                </tr>
                <tr>
                    <td>0.4 - 0.6</td>
                    <td>Medium</td>
                </tr>
                <tr>
                    <td>0.2 - 0.4</td>
                    <td>Weak</td>
                </tr>
                <tr>
                    <td>0.0 - 0.2</td>
                    <td>Very Weak</td>
                </tr>
            </table>
        </div>
    """, unsafe_allow_html=True)

# =============================================================================
# SECTION: Hospital Sensor - Detailed Correlation
# =============================================================================
st.markdown('<div class="green-divider"></div>', unsafe_allow_html=True)
st.markdown('<p class="section-header">Hospital Sensor: Detailed Correlation</p>', unsafe_allow_html=True)

col1, col2 = st.columns([2, 1])

with col1:
    st.image("hospital_sensor_correlation_matrix.png", use_column_width=True)

with col2:
    st.markdown(f"""
        <div class="insight-box">
            <h4>💡 Key Insights</h4>
            <ul>
                <li><strong>CO₂, NO, and NO₂</strong> are strongly linked (traffic pattern)</li>
                <li><strong>Noise</strong> aligns with gas pollutants but not PM</li>
                <li><strong>PM1, PM2.5, PM10</strong> have weak connections to gases</li>
            </ul>
        </div>
    """, unsafe_allow_html=True)

# =============================================================================
# FOOTER
# =============================================================================
st.markdown('<div class="green-divider"></div>', unsafe_allow_html=True)
st.markdown(f"""
    <div class="footer">
        <p style='color: {LIGHT_BLUE} !important;'>
            <strong>Emerald Green Power</strong> | DEFRA Funded Project<br>
        </p>
    </div>
""", unsafe_allow_html=True)
