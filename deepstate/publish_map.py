"""Standalone Leaflet view of the notebook's selected area and measurements.

Copyright (c) 2026 Walker Rowe. SPDX-License-Identifier: MIT.
Data source: DeepStateMap.Live (https://deepstatemap.live/en).
"""
import json
from pathlib import Path

import pandas as pd
from shapely.geometry import mapping

from hotspot_selector import _deepstate_status, LOOKBACK_DAYS, MIN_GAIN_KM2


def generate_recorded_map(history, state, directory):
    """Render the newest acknowledged alert with its original dates and metrics."""
    alerts = state.get("alerts", [])
    if not alerts:
        raise ValueError("No recorded qualifying change is available to publish")
    alert = max(alerts, key=lambda a: a["notified_at_utc"])
    epoch = int(alert["snapshot_epoch"])
    if not (history["epoch_time"] == epoch).any():
        raise ValueError("The recorded qualifying snapshot is unavailable")
    # Later snapshots on the same calendar date must not enter this replay.
    recorded_history = history.loc[history["epoch_time"] <= epoch]
    hotspot = dict(alert["details"])
    for key in ("baseline_date", "latest_date"):
        hotspot[key] = pd.Timestamp(hotspot[key])
    generate_map(recorded_history, alert["selected_area"], hotspot, directory)


def generate_map(history, area, hotspot, directory):
    """Export only source geometry/labels and public analysis results.

    Use the stored comparison snapshots, so the polygons match the reported
    dates even if the live API has advanced since the analysis. No notebook
    execution, database documents, environment variables or credentials enter
    the page.
    """
    snapshots = {}
    dates = pd.to_datetime(history["epoch_time"], unit="s").dt.normalize()
    for key in ("baseline_date", "latest_date"):
        features = []
        for row in history.loc[dates == hotspot[key]].itertuples():
            geom = row.geometry
            status = _deepstate_status(row.properties)
            if status and geom is not None and not geom.is_empty and geom.geom_type in ("Polygon", "MultiPolygon"):
                features.append({
                    "type": "Feature", "geometry": mapping(geom),
                    "properties": {"name": str(row.properties.get("name", "")), "status": status},
                })
        if not features:
            raise ValueError("No source polygons for comparison date")
        snapshots[key] = {"type": "FeatureCollection", "features": features}
    payload = {
        "area": area, "snapshots": snapshots,
        "hotspot": {key: str(value.date()) if isinstance(value, pd.Timestamp) else value
                    for key, value in hotspot.items()},
        "lookback_days": LOOKBACK_DAYS, "min_gain_km2": MIN_GAIN_KM2,
    }
    # Prevent a source label from terminating the JSON script element.
    data = json.dumps(payload, ensure_ascii=False, allow_nan=False).replace("<", "\\u003c")
    template = Path(__file__).with_name("map_template.html").read_text()
    document = template.replace("__ANALYSIS_JSON__", data)
    output = Path(directory)
    output.mkdir(parents=True, exist_ok=True)
    output.chmod(0o755)
    temporary = output / "index.html.tmp"
    temporary.write_text(document)
    temporary.chmod(0o644)
    temporary.replace(output / "index.html")
