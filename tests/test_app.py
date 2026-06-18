from ai.efficiency import calculate_efficiency
<<<<<<< HEAD


def test_efficiency():
    result = calculate_efficiency([1, 2, 3])
    assert result >= 0
=======
from ai.wastage_detection import detect_wastage
from data.database import get_status


def test_get_status_labels_stock_levels():
    assert get_status(0) == "Out of Stock"
    assert get_status(10) == "Low Stock"
    assert get_status(20) == "Available"


def test_calculate_efficiency_uses_weighted_stock_status():
    reports = [
        ("Hospital A", "Paracetamol", 50, "Available"),
        ("Hospital B", "Paracetamol", 5, "Low Stock"),
        ("Hospital C", "Paracetamol", 0, "Out of Stock"),
    ]

    assert calculate_efficiency(reports) == 50.0


def test_calculate_efficiency_handles_empty_reports():
    assert calculate_efficiency([]) == 0


def test_detect_wastage_counts_empty_and_overstocked_reports():
    reports = [
        ("Hospital A", "Paracetamol", 151, "Available"),
        ("Hospital B", "Paracetamol", 0, "Out of Stock"),
        ("Hospital C", "Paracetamol", 20, "Available"),
    ]

    assert detect_wastage(reports) == {
        "overstock_hospitals": 1,
        "critical_empty": 1,
        "wastage_risk_score": 33.33,
    }
>>>>>>> origin/main
