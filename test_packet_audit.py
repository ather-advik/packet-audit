import json,unittest
from packet_audit import audit
class T(unittest.TestCase):
 def test_gap_duplicate_regression(self):
  rows=[{'sequence':2,'timestamp':'2026-01-01T00:00:00Z'},{'sequence':4,'timestamp':'2026-01-01T00:00:01Z'},{'sequence':4,'timestamp':'2026-01-01T00:00:02Z'},{'sequence':1,'timestamp':'2026-01-01T00:00:03Z'}]
  r=audit(map(json.dumps,rows)); self.assertEqual([x['kind'] for x in r['findings']],['sequence_gap','duplicate_sequence','sequence_regression'])
 def test_invalid(self): self.assertEqual(audit(['{}'])['findings'][0]['kind'],'invalid_record')
if __name__=='__main__':unittest.main()
