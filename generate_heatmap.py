"""
ParkHive Parking Risk Heatmap
--------------------------------
Generates an interactive Leaflet map (via folium) visualizing illegal-parking-fine density and
congestion risk across Bangalore zones — the kind of insight referenced in ParkHive's
"parking crisis by the numbers" slide (₹500 fines, 30% of urban traffic being cars, etc).

Run:
    pip install -r requirements.txt
    python generate_heatmap.py
Opens/saves parking_risk_map.html — open it in any browser.
"""

import folium
from folium.plugins import HeatMap
from data.zone_data import ZONES, risk_score

BANGALORE_CENTER = [12.9716, 77.5946]


def build_map():
    m = folium.Map(location=BANGALORE_CENTER, zoom_start=12, tiles="cartodbpositron")

    heat_data = [[z["lat"], z["lon"], risk_score(z)] for z in ZONES]
    HeatMap(heat_data, radius=35, blur=25, max_zoom=13).add_to(m)

    for z in ZONES:
        score = risk_score(z)
        color = "red" if score >= 7 else "orange" if score >= 5 else "green"
        folium.CircleMarker(
            location=[z["lat"], z["lon"]],
            radius=8,
            color=color,
            fill=True,
            fill_opacity=0.8,
            popup=folium.Popup(
                f"<b>{z['name']}</b><br>"
                f"Risk score: {score}/10<br>"
                f"Fine incidents/month: {z['fine_incidents_per_month']}<br>"
                f"Congestion index: {z['avg_congestion_index']}/10",
                max_width=250,
            ),
        ).add_to(m)

    return m


if __name__ == "__main__":
    m = build_map()
    output_path = "parking_risk_map.html"
    m.save(output_path)
    print(f"Map saved to {output_path} — open it in a browser to explore.")

    print("\nZone risk ranking (highest risk first):")
    ranked = sorted(ZONES, key=risk_score, reverse=True)
    for z in ranked:
        print(f"  {z['name']}: {risk_score(z)}/10")
