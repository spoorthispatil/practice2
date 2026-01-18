from leap import leap_year
def test_leap1():
    assert leap_year(2020)==True
def test_leap2():
    assert leap_year(1900)==False   
def test_leap3():
    assert leap_year(2000)==True