def normalize_text(value):
    if not value:
        return "unknown"
    return value.strip().lower()

def safe_float(value):
    try:
        return float(value)
    except:
        return 0.0