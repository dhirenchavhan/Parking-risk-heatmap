# ParkHive Parking Risk Heatmap

An interactive geospatial heatmap of illegal-parking-fine density and congestion risk across
Bangalore zones — the kind of insight referenced in ParkHive's "parking crisis by the numbers"
slide (₹500 fines for illegal parking, 30% of urban traffic being cars, ₹20,000 Cr annual
congestion cost).

## Data
`data/zone_data.py` contains synthetic per-zone data (fine incidents/month, congestion index)
modeled on the deck's figures. In production this would be sourced from BBMP / Bangalore Traffic
Police open data. The composite **risk score** (0-10) is computed as a weighted blend of
normalized fine density (60%) and congestion index (40%).

## What it does
- Renders an interactive Leaflet heatmap (via `folium`) centered on Bangalore
- Overlays color-coded markers per zone (green/orange/red by risk tier) with popups showing
  the underlying numbers
- Prints a ranked risk table to the console

## Run it
```bash
pip install -r requirements.txt
python generate_heatmap.py
```
Open the generated `parking_risk_map.html` in any browser.

## Tech stack
Python, folium (Leaflet.js wrapper).

## Possible extensions
- Replace synthetic data with real BBMP traffic-violation open data
- Layer in live ParkHive operator-lot density to show where new lots would relieve the most risk
- Add a time slider to show risk changes by hour of day
