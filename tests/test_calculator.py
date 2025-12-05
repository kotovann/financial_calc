import pytest
from calculator import  calculate_simple_interest, calculate_compound_interest,  calculate_tax


def test_calc_simple_interest():
    assert calculate_simple_interest(1, 2, 3) == 0.06
    assert calculate_simple_interest(10, 20, 30) == 60.0
    assert calculate_simple_interest(0, 0, 0) == 0
    with pytest.raises(ValueError):
        calculate_simple_interest(1, 2, -3)
    with pytest.raises(ValueError):
        calculate_simple_interest(1, -2, 3)
    with pytest.raises(ValueError):
        calculate_simple_interest(-1, 2, 3)
    
def test_calc_compound_interest():
    assert calculate_compound_interest(100, 100, 1) == 200
    assert calculate_compound_interest(3, 200, 1, 4) == 15.1875
    assert calculate_compound_interest(0, 0, 0) == 0
    with pytest.raises(ValueError):
        calculate_compound_interest(1, 2, 3, -1)
    with pytest.raises(ValueError):
        calculate_compound_interest(1, 2, 3, 1.0)
    
def test_calc_tax():
    assert calculate_tax(20, 2) == 0.4
    assert calculate_tax(200, 13) == 26
    assert calculate_tax(0, 0) == 0
    with pytest.raises(ValueError):
        calculate_tax(100, -100)
    with pytest.raises(ValueError):
        calculate_tax(100, 101)
# Правильность расчёта (минимум 2 примера)

# Работу с нулевыми значениями

# Вызов ValueError при отрицательных значениях