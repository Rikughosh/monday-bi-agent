from cleaning import normalize_text, safe_float
from datetime import datetime

def analyze_pipeline(items, sector=None):
    total = 0
    missing_revenue = 0

    for item in items:
        revenue = 0
        item_sector = None

        for col in item["column_values"]:
            if col["id"] == "sector":
                item_sector = normalize_text(col["text"])
            if col["id"] in ["deal_value", "revenue"]:
                revenue = safe_float(col["text"])
                if revenue == 0:
                    missing_revenue += 1

        if sector:
            if item_sector != normalize_text(sector):
                continue

        total += revenue

    return total, missing_revenue