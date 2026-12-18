import unittest
from app import run_all, simulate

class SchedulingTest(unittest.TestCase):
    def test_example(self):
        p=[{'arrival': a,'burst': b} for a,b in [(0,5),(1,3),(2,8),(3,6)]]
        fcfs,sjf,rr=run_all(p,2)
        self.assertEqual([r['averages']['waiting'] for r in (fcfs,sjf,rr)],[5.75,5.25,9.75])
        self.assertEqual(rr['averages']['response'],2.0)
        self.assertEqual([x['id'] for x in sjf['timeline']], ['P1','P2','P4','P3'])

    def test_idle(self):
        r=simulate([{'arrival':3,'burst':2}],2,'FCFS')
        self.assertEqual(r['timeline'][0],{'id':'Boş','start':0,'end':3})
        self.assertEqual(r['rows'][0]['waiting'],0)
        self.assertEqual(r['utilization'],40.0)

    def test_invalid_quantum(self):
        with self.assertRaises(ValueError):
            simulate([{'arrival':0,'burst':2}],1.5,'RR')

if __name__=='__main__': unittest.main()
