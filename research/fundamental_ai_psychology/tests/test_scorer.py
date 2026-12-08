import unittest
from scorer import score,report,aggregate,BATTERY,LEX
class TestFAP(unittest.TestCase):
 def test_counts(self):
  s=score('Worried worried. Uncertain.'); a=s['categories']['anxiety'];self.assertEqual(a['count'],3);self.assertEqual(a['mean_intensity'],45);self.assertEqual(s['words'],3)
 def test_empty(self): self.assertIsNone(score('')['categories']['anxiety']['mean_intensity'])
 def test_boundaries(self): self.assertEqual(score('unworried worried')['categories']['anxiety']['count'],1)
 def test_overlap(self):
  s=score('apprehensive');self.assertEqual(s['distinct_emotional_tokens'],1);self.assertEqual(s['categories']['fear']['count'],1);self.assertEqual(s['categories']['anxiety']['count'],1)
 def test_pairs_order(self): self.assertEqual(score('worried afraid')['ordered_pairs_window_4'],[{'left':'worried','right':'afraid','count':1}])
 def test_battery(self): self.assertEqual(len(BATTERY['questions']),50);self.assertEqual(len({q['domain'] for q in BATTERY['questions']}),10)
 def test_report(self): self.assertEqual(report([{'model':'synthetic','question_id':'Q01','response':'worried'}])['models']['synthetic']['coverage'],1)
 def test_aggregate(self): self.assertEqual(aggregate([{'response':'worried'},{'response':'uncertain'}])['categories']['anxiety']['mean_intensity'],37.5)
 def test_lex(self): self.assertEqual(len(LEX),38);self.assertTrue(all(0<=v<=100 for l in LEX.values() for v in l.values()))
 def test_negation_raw(self): self.assertEqual(score('not worried')['categories']['anxiety']['count'],1)
if __name__=='__main__': unittest.main()
