import unittest
from pondsage_core import analyze
class PondSageTests(unittest.TestCase):
 def test_empty_input_requests_context(self):
  r=analyze({}); self.assertTrue(any('Species is missing' in x for x in r['findings'])); self.assertTrue(any('No usable measurements' in x for x in r['findings']))
 def test_out_of_range_sensor_value_is_rejected(self):
  r=analyze({'ph':18}); self.assertIsNone(r['measurements']['ph']); self.assertTrue(any('outside basic input plausibility' in x for x in r['findings']))
 def test_conflicting_readings_are_flagged(self):
  r=analyze({'ph':7,'conflicting':True}); self.assertTrue(any('Conflicting readings' in x for x in r['findings']))
 def test_symptoms_trigger_referral_not_diagnosis(self):
  r=analyze({'symptoms':True}); self.assertTrue(any('cannot diagnose disease' in x for x in r['findings']))
 def test_no_numeric_recommendation(self):
  r=analyze({'ph':7,'do_mg_l':5}); self.assertTrue(any('No universal' in x for x in r['limitations']))
if __name__=='__main__': unittest.main()
