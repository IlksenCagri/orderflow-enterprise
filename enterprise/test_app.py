"""Regression suite against the independent demo using synthetic isolated sessions."""
import concurrent.futures
import sqlite3
import unittest
import uuid
from datetime import datetime, timedelta, timezone
from fastapi.testclient import TestClient
from app import app, db

class DemoTests(unittest.TestCase):
    def setUp(self):
        self.c = TestClient(app, raise_server_exceptions=False)
        self.assertEqual(self.c.get('/api/state').status_code,401)
        self.assertEqual(self.c.post('/api/start').status_code,200)
        self.login('operator')

    def login(self,u):
        self.assertEqual(self.c.post('/api/role',json={'username':u,'password':u+'-demo'}).status_code,200)

    def act(self,a,expected=200,**kw):
        r=self.c.post('/api/action',json={'action':a,**kw})
        self.assertEqual(r.status_code,expected,r.text)
        return r.json()

    def state(self):
        return self.c.get('/api/state').json()

    def draft(self,expected=200,**kw):
        return self.act('draft',expected,**({'customer':1,'product':'Marine fuel A','qty':100,'base':2000,'payment':'Cash','request_id':uuid.uuid4().hex}|kw))

    def submitted(self,**kw):
        i=self.draft(**kw)['id']
        self.act('submit',id=i)
        return i

    def stale(self):
        # Test fixture only: age a local synthetic snapshot without waiting.
        with db(self.c.cookies.get('demo')) as c:
            c.execute("UPDATE settings SET value=? WHERE key='erp_refresh'",((datetime.now(timezone.utc)-timedelta(minutes=20)).isoformat(),))

    def test_tc01_drafts_and_validation(self):
        self.draft(400,qty=0)
        self.draft(400,qty='abc')
        self.draft(400,base=None)
        self.draft(400,product='unknown')
        self.draft(404,customer=999)
        self.act('draft',400,customer=1,qty=100)
        x=self.draft()
        self.assertEqual(x['status'],'Draft')
        self.assertEqual(self.state()['orders'][0]['product'],'Marine fuel A')
        self.assertEqual(self.state()['customers'][0]['reserved'],0)

    def test_tc02_independent_reference_prices(self):
        expected={'Cash':2520,'30 days':2583,'45 days':2615,'60 days':2646,'Credit card':2596}
        for payment,value in expected.items():
            self.draft(payment=payment)
            self.assertEqual(self.state()['orders'][0]['price'],value,payment)
        self.draft(base=1,qty=1,payment='Cash')
        self.assertEqual(self.state()['orders'][0]['price'],1)

    def test_tc03_tc09_terms_and_snapshots(self):
        i=self.submitted()
        original=self.state()['orders'][0]
        d=self.draft()['id']
        self.act('propose',404,customer=999,markup=800)
        self.act('propose',customer=1,markup=800)
        terms=next(t for t in self.state()['terms'] if t['status']=='Pending')
        self.assertEqual(self.state()['customers'][0]['markup'],500)
        self.act('terms_approve',403,id=terms['id'])
        self.login('approver')
        self.act('terms_approve',id=terms['id'])
        self.assertEqual(self.state()['customers'][0]['markup'],800)
        self.login('operator')
        self.act('submit',id=d)
        byid={o['id']:o for o in self.state()['orders']}
        self.assertEqual(byid[i]['price'],original['price'])
        self.assertEqual(byid[i]['terms_version'],original['terms_version'])
        self.assertEqual(byid[d]['price'],2592)
        self.assertEqual(byid[d]['terms_version'],terms['id'])

    def test_tc04_tc05_risk_refresh_and_staleness(self):
        s=self.state()
        self.assertEqual(s['customers'][0]['available'],11500000)
        self.assertTrue(s['customers'][0]['fresh'])
        self.act('refresh',403)
        self.stale()
        self.assertFalse(self.state()['customers'][0]['fresh'])
        i=self.submitted()
        self.assertEqual(self.state()['orders'][0]['status'],'Intelligence Review')
        self.login('analyst')
        self.act('resolve',409,id=i,note='Check')
        self.act('refresh')
        self.assertTrue(self.state()['customers'][0]['fresh'])
        self.act('resolve',id=i,note='Snapshot reconciled')
        self.assertEqual(self.state()['orders'][0]['status'],'Submitted')
        self.login('operator')
        j=self.submitted(customer=3,qty=1000)
        self.assertEqual(self.state()['orders'][0]['status'],'Intelligence Review')

    def test_tc05_stale_at_approval(self):
        i=self.submitted()
        self.stale()
        self.login('approver')
        r=self.act('approve',id=i)
        self.assertEqual(r['status'],'Intelligence Review')

    def test_tc06_tc08_tc16_duplicate_and_withdraw(self):
        q=uuid.uuid4().hex
        i=self.draft(request_id=q)['id']
        self.assertEqual(self.draft(request_id=q)['id'],i)
        self.draft(409,request_id=q,qty=50)
        self.assertEqual(len(self.state()['orders']),1)
        self.act('submit',id=i)
        self.act('submit',409,id=i)
        self.assertEqual(self.state()['customers'][0]['reserved'],252000)
        self.act('withdraw',id=i)
        self.act('withdraw',409,id=i)
        self.assertEqual(self.state()['customers'][0]['reserved'],0)

    def test_tc16_parallel_duplicate_requests(self):
        q=uuid.uuid4().hex
        payload={'action':'draft','customer':1,'product':'Marine fuel A','qty':100,'base':2000,'payment':'Cash','request_id':q}
        cookie=self.c.cookies.get('demo')
        def post(p):
            with TestClient(app) as c:
                c.cookies.set('demo',cookie)
                r=c.post('/api/action',json=p)
                return r.status_code,r.json()
        with concurrent.futures.ThreadPoolExecutor(max_workers=2) as ex:
            results=list(ex.map(post,[payload,payload]))
        self.assertEqual([r[0] for r in results],[200,200])
        self.assertEqual(results[0][1]['id'],results[1][1]['id'])
        i=results[0][1]['id']
        with concurrent.futures.ThreadPoolExecutor(max_workers=2) as ex:
            results=list(ex.map(post,[{'action':'submit','id':i}]*2))
        self.assertEqual(sorted(r[0] for r in results),[200,409])
        self.assertEqual(self.state()['customers'][0]['reserved'],252000)

    def test_tc07_approval_and_rejection(self):
        i=self.submitted()
        self.act('approve',403,id=i)
        self.login('admin')
        self.act('approve',403,id=i)
        self.login('approver')
        self.act('approve',id=i)
        self.act('approve',409,id=i)
        self.login('operator')
        j=self.submitted()
        self.login('approver')
        self.act('reject',400,id=j)
        self.act('reject',id=j,note='Synthetic rejection')
        self.assertEqual(self.state()['orders'][0]['status'],'Rejected')

    def test_tc10_tc17_structured_audit(self):
        i=self.submitted()
        self.assertEqual(self.state()['audit'],[])
        self.act('delete_audit',400,id=i)
        self.login('admin')
        events=self.state()['audit']
        self.assertTrue(any(a['action']=='submit' and a['entity_type']=='order' and a['entity_id']==i and a['actor']=='operator' and a['stamp'] for a in events))

    def test_tc11_tc12_tc14_tc19_owner_scope_and_attachment(self):
        i=self.submitted()
        self.act('message',id=i,note='Fictional note')
        self.act('attach',id=i,name='demo.txt',data='aGVsbG8=')
        self.act('attach',400,id=i,name='demo.pdf',data='aGVsbG8=')
        self.act('attach',400,id=i,name='demo.txt',data='/w==')
        self.assertEqual(self.c.get('/api/attachment/1').content,b'hello')
        self.assertTrue(self.state()['mail'])
        self.login('operator2')
        for field in ('orders','mail','messages','attachments'):
            self.assertEqual(self.state()[field],[],field)
        self.act('withdraw',404,id=i)
        self.assertEqual(self.c.get('/api/attachment/1').status_code,404)
        with TestClient(app) as d:
            d.post('/api/start')
            d.post('/api/role',json={'username':'admin','password':'admin-demo'})
            self.assertEqual(d.get('/api/state').json()['orders'],[])
            self.assertEqual(d.get('/api/attachment/1').status_code,404)

    def test_tc20_backup_recovery_and_fk(self):
        i=self.submitted()
        self.login('approver')
        self.act('approve',id=i)
        self.login('admin')
        self.act('backup')
        self.act('archive',id=i)
        self.act('recover')
        self.assertEqual(self.state()['orders'][0]['archived'],0)
        self.assertTrue(any(a['action']=='recover' for a in self.state()['audit']))
        with db(self.c.cookies.get('demo')) as c:
            self.assertEqual(c.execute('PRAGMA foreign_key_check').fetchall(),[])
            with self.assertRaises(sqlite3.IntegrityError):
                c.execute("INSERT INTO terms(customer,markup,status,owner) VALUES(999,100,'Pending','operator')")

if __name__=='__main__': unittest.main()
