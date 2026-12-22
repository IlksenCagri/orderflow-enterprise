import unittest
from engine import Engine, money
class EngineTests(unittest.TestCase):
    def test_price(self):
        self.assertEqual(Engine().draft(100,20,"0.05").total,money(2100))
    def test_limit(self):
        e=Engine(); o=e.draft(1000,20,0); e.submit(o)
        self.assertEqual(o.status,"Review Required")
        with self.assertRaises(ValueError): e.decide(o,"approver",True)
    def test_reservation(self):
        e=Engine(); o=e.draft(100,20,0); e.submit(o)
        self.assertEqual(e.available(),money(6000))
        e.decide(o,"approver",False,"Cancelled")
        self.assertEqual(e.available(),money(8000))
    def test_role(self):
        e=Engine(); o=e.draft(1,20,0); e.submit(o)
        with self.assertRaises(PermissionError): e.decide(o,"operator",True)
    def test_duplicate(self):
        e=Engine(); o=e.draft(1,20,0); e.submit(o)
        with self.assertRaises(ValueError): e.submit(o)
if __name__=="__main__": unittest.main()
