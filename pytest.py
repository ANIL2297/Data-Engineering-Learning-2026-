import mathlib

def test_calc_total():
    total = mathlib.cal_total(4,5)
    assert total == 9

def test_multiply_calc():
    result =  mathlib.calc_multiply(10,3)
    assert result == 30
