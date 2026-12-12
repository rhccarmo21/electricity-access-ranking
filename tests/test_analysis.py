import unittest
from decimal import Decimal as D
from src.analyze import analyze, deficit_rate, rank, read, validate

class AnalysisTests(unittest.TestCase):
    def test_complement(self):
        self.assertEqual(deficit_rate('5.4'), D('94.6'))
        self.assertEqual(deficit_rate('100'), D(0))
    def test_invalid(self):
        for x in ('-1','101','NaN'):
            with self.assertRaises(ValueError): deficit_rate(x)
    def test_rank(self):
        self.assertEqual(rank(read('low_access_2024.csv'),'access_pct')[0]['iso3'],'SSD')
        self.assertEqual(rank(read('high_deficit_2024.csv'),'deficit_million',True)[0]['iso3'],'NGA')
    def test_validation(self):
        low, high, br = read('low_access_2024.csv'),read('high_deficit_2024.csv'),read('brazil_2025.csv')
        validate(low,high,br)
        with self.assertRaises(ValueError): validate(low[:-1],high,br)
    def test_metrics(self):
        a=analyze()
        self.assertEqual(a['top3_deficit_million'],D('229.2'))
        self.assertEqual(a['top20_global_share_pct_approx'],D('78.0'))
        self.assertEqual(a['brazil_urban_rural_gap_pp'],D('0.6'))
        self.assertEqual(a['north_rural_no_grid_pct_approx'],D('15.1'))
        self.assertEqual(a['low_access_economies_below_50_pct'],15)

if __name__=='__main__': unittest.main()
