"""
Synthetic zone-level data for Bangalore parking hotspots, modeled after the pitch deck's
"parking crisis by the numbers" slide (illegal fines, congestion cost, circling behavior).

In a production version, illegal-parking-fine density and congestion data would come from
BBMP/traffic police open data portals; this synthetic dataset lets the heatmap logic be built
and tested without waiting on data access.
"""

ZONES = [
    {"name": "Koramangala", "lat": 12.9352, "lon": 77.6245, "fine_incidents_per_month": 210, "avg_congestion_index": 8.2},
    {"name": "Indiranagar", "lat": 12.9719, "lon": 77.6412, "fine_incidents_per_month": 185, "avg_congestion_index": 7.8},
    {"name": "MG Road", "lat": 12.9756, "lon": 77.6068, "fine_incidents_per_month": 260, "avg_congestion_index": 9.1},
    {"name": "HSR Layout", "lat": 12.9116, "lon": 77.6389, "fine_incidents_per_month": 120, "avg_congestion_index": 6.5},
    {"name": "Whitefield", "lat": 12.9698, "lon": 77.7500, "fine_incidents_per_month": 95, "avg_congestion_index": 6.0},
    {"name": "Jayanagar", "lat": 12.9308, "lon": 77.5838, "fine_incidents_per_month": 80, "avg_congestion_index": 5.5},
    {"name": "Electronic City", "lat": 12.8452, "lon": 77.6602, "fine_incidents_per_month": 70, "avg_congestion_index": 5.2},
    {"name": "Malleshwaram", "lat": 13.0035, "lon": 77.5709, "fine_incidents_per_month": 60, "avg_congestion_index": 4.8},
]


def risk_score(zone: dict) -> float:
    """
    Composite risk score (0-10 scale) combining normalized fine density and congestion.
    Higher score = higher risk of illegal-parking fines and wasted circling time.
    """
    max_fines = max(z["fine_incidents_per_month"] for z in ZONES)
    fine_norm = zone["fine_incidents_per_month"] / max_fines
    congestion_norm = zone["avg_congestion_index"] / 10.0
    return round((0.6 * fine_norm + 0.4 * congestion_norm) * 10, 2)
