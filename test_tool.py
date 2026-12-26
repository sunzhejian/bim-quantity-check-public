import unittest
from tool import audit
class TestDemo(unittest.TestCase):
 def test_units(self):
  r=audit([{"item_id":"A","unit":"m","quantity":"2.1"},{"item_id":"B","unit":"m3","quantity":"4"}])
  self.assertEqual(r["totals"],{"m":"2.1","m3":"4"})
 def test_duplicate(self):
  r=audit([{"item_id":"A","unit":"ea","quantity":"1"}]*2);self.assertEqual(r["status"],"issues");self.assertEqual(r["totals"],{"ea":"1"})
 def test_bad(self):
  r=audit([{"item_id":"","unit":"?","quantity":"NaN"}]);self.assertEqual(len(r["errors"][0]["issues"]),3)
 def test_negative(self):self.assertEqual(audit([{"item_id":"A","unit":"kg","quantity":"-1"}])["totals"],{})
