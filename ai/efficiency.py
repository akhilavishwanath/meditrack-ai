def calculate_efficiency(reports):
    if not reports:
        return 0

    valid_reports = [r for r in reports if isinstance(r, (list, tuple)) and len(r) > 3]

    total = len(valid_reports)

    if total == 0:
        return 0

    available = len([r for r in valid_reports if r[3] == "Available"])
    low = len([r for r in valid_reports if r[3] == "Low Stock"])
    out = len([r for r in valid_reports if r[3] == "Out of Stock"])

    score = ((available * 1.0) + (low * 0.5) + (out * 0.0)) / total * 100

    return round(score, 2)
