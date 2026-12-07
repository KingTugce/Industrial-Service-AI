import unittest
from service import intake

class TestIntake(unittest.TestCase):
    def test_draft(self):
        r = intake('DEMO-P100', 'Routine replacement', 'filter', 2, safety_reviewed=True)
        self.assertEqual(r['subtotal_cents'], 9000)
        self.assertEqual(r['source'], 'SYNTHETIC-CATALOG-001')
        self.assertEqual(r['status'], 'pending_human_approval')
        self.assertTrue(r['synthetic'])
        self.assertFalse(r['send_allowed'])
    def test_hazard(self):
        for issue in ['smoke', 'guard removed', 'electrical shock', 'overheating', 'jammed']:
            r = intake('DEMO-P100', issue, 'filter', 1, safety_reviewed=True)
            self.assertEqual(r['status'], 'escalate')
            self.assertNotIn('subtotal_cents', r)
    def test_default_escalation(self):
        self.assertEqual(intake('DEMO-P100', 'routine', 'filter', 1)['status'], 'escalate')
    def test_unknown(self):
        self.assertEqual(intake('UNKNOWN', 'routine', 'filter', 1, safety_reviewed=True)['status'], 'clarify')
    def test_quantity(self):
        for q in [0, -1, 101, True, 1.5]:
            self.assertEqual(intake('DEMO-P100', 'routine', 'filter', q, safety_reviewed=True)['status'], 'clarify')

if __name__ == '__main__': unittest.main()
