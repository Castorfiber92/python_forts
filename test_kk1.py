from kk1 import sum_color, find_last_date

import pandas as pd
data = pd.read_csv('kk1/data/test_data.csv')


def test_sum_color():
    assert sum_color(data, 'red') == 43

def test_find_last_date():
    assert str(find_last_date(data)) == '2025-09-14 00:00:00'
