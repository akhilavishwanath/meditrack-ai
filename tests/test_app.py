from ai.efficiency import calculate_efficiency


def test_efficiency():
    result = calculate_efficiency([1, 2, 3])
    assert result >= 0
