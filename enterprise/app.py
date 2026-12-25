"""Independent synthetic portfolio demo. No production data or integrations."""
from contextlib import contextmanager, closing
from datetime import datetime, timezone
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
import base64
import hashlib
import hmac
import json
import os
import re
import secrets
import sqlite3
import tempfile
import threading
import time

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import FileResponse, JSONResponse, Response

ROOT = Path(__file__).resolve().parent
DATA = Path(tempfile.mkdtemp(prefix="orderflow-"))
app = FastAPI(title="OrderFlow Enterprise demo", version="1.1")
USERS = {
    "operator": ("Operator", "operator-demo"),
    "operator2": ("Operator", "operator2-demo"),
    "approver": ("Approver", "approver-demo"),
    "analyst": ("Analyst", "analyst-demo"),
    "admin": ("Administrator", "admin-demo"),
}
PAYMENTS = {"Cash": 0, "30 days": 250, "45 days": 375, "60 days": 500, "Credit card": 300}
PRODUCTS = ("Marine fuel A", "Marine fuel B")
RESERVED = ("Submitted", "Approved", "Intelligence Review", "Held")
FRESHNESS_SECONDS = 900
TTL_SECONDS = 3600
sessions = {}
lock = threading.RLock()


def utc_now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def bad(message, status=400):
    raise HTTPException(status, message)


def integer(p, key, minimum=1, maximum=1_000_000, default=None):
    v = p.get(key, default)
    if type(v) is not int or not minimum <= v <= maximum:
        bad(f"{key} must be an integer between {minimum} and {maximum}")
    return v


def string(p, key, limit, default="", required=False):
    v = p.get(key, default)
    if not isinstance(v, str) or len(v) > limit or (required and not v.strip()):
        bad(f"Invalid {key}")
    return v


@app.middleware("http")
async def guard(req, call_next):
    if req.method == "POST":
        length = req.headers.get("content-length", "0")
        if req.headers.get("sec-fetch-site") == "cross-site" or not length.isdigit() or int(length) > 400000:
            return JSONResponse({"detail": "Request rejected"}, status_code=400)
    res = await call_next(req)
    res.headers["X-Content-Type-Options"] = "nosniff"
    res.headers["X-Frame-Options"] = "DENY"
    res.headers["Cache-Control"] = "no-store"
    return res


@contextmanager
def db(s):
    with closing(sqlite3.connect(DATA / f"{s}.sqlite", timeout=10)) as c:
        c.row_factory = sqlite3.Row
        c.execute("PRAGMA foreign_keys=ON")
        c.execute("BEGIN IMMEDIATE")
        try:
            yield c
            c.commit()
        except Exception:
            c.rollback()
            raise


def rows(c, q, args=()):
    return [dict(x) for x in c.execute(q, args)]


def init(s):
    with db(s) as c:
        schema = [
            "CREATE TABLE customers(id INTEGER PRIMARY KEY, advisor TEXT NOT NULL, name TEXT NOT NULL, credit INTEGER, debt INTEGER, checks INTEGER, markup INTEGER)",
            "CREATE TABLE terms(id INTEGER PRIMARY KEY AUTOINCREMENT, customer INTEGER NOT NULL REFERENCES customers(id), markup INTEGER NOT NULL, status TEXT NOT NULL, owner TEXT NOT NULL)",
            "CREATE TABLE orders(id INTEGER PRIMARY KEY AUTOINCREMENT, customer INTEGER NOT NULL REFERENCES customers(id), product TEXT NOT NULL, qty INTEGER, price INTEGER, total INTEGER, status TEXT, note TEXT, archived INTEGER DEFAULT 0, owner TEXT NOT NULL, payment TEXT, base INTEGER, vat INTEGER, finance INTEGER, markup INTEGER, terms_version INTEGER NOT NULL REFERENCES terms(id), request_id TEXT NOT NULL, fingerprint TEXT NOT NULL, UNIQUE(owner, request_id))",
            "CREATE TABLE audit(id INTEGER PRIMARY KEY, actor TEXT, action TEXT, entity_type TEXT, entity_id INTEGER, event TEXT, stamp TEXT)",
            "CREATE TABLE mail(id INTEGER PRIMARY KEY, owner TEXT NOT NULL, order_id INTEGER REFERENCES orders(id), recipient TEXT, subject TEXT, body TEXT)",
            "CREATE TABLE messages(id INTEGER PRIMARY KEY, order_id INTEGER NOT NULL REFERENCES orders(id), actor TEXT, body TEXT)",
            "CREATE TABLE attachments(id INTEGER PRIMARY KEY, order_id INTEGER NOT NULL REFERENCES orders(id), name TEXT, data TEXT)",
            "CREATE TABLE settings(key TEXT PRIMARY KEY, value TEXT NOT NULL)",
            "CREATE INDEX orders_owner_idx ON orders(owner, status)",
            "CREATE INDEX terms_active_idx ON terms(customer, status, id)",
        ]
        for q in schema:
            c.execute(q)
        c.execute("INSERT INTO settings VALUES (?,?)", ("erp_refresh", utc_now()))
        fixtures = [(1,"Northstar","Harbor Trading",10000000,2000000,500000,500),
                    (2,"Northstar","Atlas Marine",8000000,3000000,1000000,650),
                    (3,"Bluewater","Cedar Logistics",6000000,4500000,1000000,400)]
        c.executemany("INSERT INTO customers VALUES(?,?,?,?,?,?,?)", fixtures)
        c.executemany("INSERT INTO terms(customer,markup,status,owner) VALUES(?,?,'Approved','seed')",
                      [(i, m) for i, _, _, _, _, _, m in fixtures])
    with closing(sqlite3.connect(DATA / f"{s}.erp.sqlite")) as e:
        with e:
            e.execute("CREATE TABLE ledger(customer INTEGER, kind TEXT, amount INTEGER)")
            e.executemany("INSERT INTO ledger VALUES(?,?,?)",
                          [(i,k,v) for i,_,_,credit,debt,checks,_ in fixtures
                           for k,v in (("credit",credit),("debt",debt),("checks",checks))])


def audit(c, actor, action, entity_type="session", entity_id=None, event=""):
    c.execute("INSERT INTO audit(actor,action,entity_type,entity_id,event,stamp) VALUES(?,?,?,?,?,?)",
              (actor, action, entity_type, entity_id, event, utc_now()))


def mail(c, owner, subject, body, order_id=None):
    c.execute("INSERT INTO mail(owner,order_id,recipient,subject,body) VALUES(?,?,?,?,?)",
              (owner, order_id, "demo@example.invalid", subject, body))


def active_terms(c, customer):
    t = c.execute("SELECT * FROM terms WHERE customer=? AND status='Approved' ORDER BY id DESC LIMIT 1", (customer,)).fetchone()
    if not t:
        bad("No approved terms", 409)
    return t


def risk(c, customer):
    record = c.execute("SELECT * FROM customers WHERE id=?", (customer,)).fetchone()
    if not record:
        bad("Customer not found", 404)
    x = dict(record)
    x["reserved"] = c.execute(
        "SELECT COALESCE(SUM(o.total),0) FROM orders o JOIN customers u ON u.id=o.customer WHERE u.advisor=? AND o.status IN ('Submitted','Approved','Intelligence Review','Held')",
        (x["advisor"],)).fetchone()[0]
    group = c.execute("SELECT SUM(credit),SUM(debt),SUM(checks) FROM customers WHERE advisor=?", (x["advisor"],)).fetchone()
    x["available"] = group[0] - group[1] - group[2] - x["reserved"]
    row = c.execute("SELECT value FROM settings WHERE key='erp_refresh'").fetchone()
    x["source_timestamp"] = row[0] if row else None
    try:
        age = time.time() - datetime.fromisoformat(x["source_timestamp"]).timestamp()
        x["fresh"] = 0 <= age <= FRESHNESS_SECONDS
    except (TypeError, ValueError):
        x["fresh"] = False
    x["terms_version"] = active_terms(c, customer)["id"]
    return x


def price(base, markup, payment):
    if not isinstance(payment, str) or payment not in PAYMENTS:
        bad("Unsupported payment")
    return int((Decimal(base) * (1 + Decimal(markup) / 10000) * Decimal("1.20") *
                (1 + Decimal(PAYMENTS[payment]) / 10000)).quantize(Decimal(1), rounding=ROUND_HALF_UP))


def find_order(c, i, role, actor):
    o = c.execute("SELECT * FROM orders WHERE id=?", (i,)).fetchone()
    if not o or (role == "Operator" and o["owner"] != actor):
        bad("Order not found", 404)
    return o


@app.get("/")
def home():
    return FileResponse(ROOT / "index.html")


@app.post("/api/start")
def start(req: Request):
    with lock:
        now = time.time()
        for k, v in list(sessions.items()):
            if now - v[1] > TTL_SECONDS:
                # A worker may still be completing a short request; leave its files
                # until a later cleanup rather than deleting an open database.
                if v[2].acquire(blocking=False):
                    try:
                        sessions.pop(k, None)
                        for f in DATA.glob(k + "*"):
                            f.unlink(missing_ok=True)
                    finally:
                        v[2].release()
        if len(sessions) >= 100:
            bad("Demo capacity reached; try later", 429)
        s = secrets.token_hex(24)
        init(s)
        sessions[s] = [None, now, threading.RLock()]
    response = JSONResponse({"ok": True})
    response.set_cookie("demo", s, httponly=True, samesite="strict",
                        secure=bool(os.getenv("RENDER")), max_age=TTL_SECONDS)
    return response


@contextmanager
def session(req, authenticated=True):
    s = req.cookies.get("demo")
    with lock:
        v = sessions.get(s)
        if not v or time.time() - v[1] > TTL_SECONDS:
            bad("Start a new demo session", 401)
        v[2].acquire()
    try:
        actor = v[0]
        if authenticated and not actor:
            bad("Sign in to a demo account", 401)
        yield s, actor, USERS[actor][0] if actor else None
    finally:
        v[2].release()


@app.post("/api/role")
def role(req: Request, p: dict):
    u = string(p, "username", 40, required=True)
    pw = string(p, "password", 80, required=True)
    if u not in USERS or not hmac.compare_digest(pw, USERS[u][1]):
        bad("Invalid demo credentials", 401)
    with session(req, authenticated=False) as (s, _, _):
        with db(s) as c:
            audit(c, u, "login")
        sessions[s][0] = u
    return {"ok": True}


@app.get("/api/state")
def state(req: Request):
    with session(req) as (s, actor, r), db(s) as c:
        # The independent demo uses a shared synthetic review queue, not department
        # assignments. Operators are scoped to their own orders, messages and outbox.
        query_scope = "(?!='Operator' OR o.owner=?) AND (o.archived=0 OR ?='Administrator')"
        args = (r, actor, r)
        return dict(
            role=r, user=actor, products=PRODUCTS,
            erp_refresh=rows(c,"SELECT value FROM settings WHERE key='erp_refresh'")[0]["value"],
            backup=(DATA/f"{s}.backup.json").exists(),
            customers=[risk(c,x["id"]) for x in rows(c,"SELECT id FROM customers")],
            orders=rows(c,"SELECT o.*,u.name FROM orders o JOIN customers u ON u.id=o.customer WHERE "+query_scope+" ORDER BY o.id DESC",args),
            terms=rows(c,"SELECT * FROM terms WHERE ?!='Operator' OR status='Approved' OR owner=? ORDER BY id DESC",(r,actor)),
            audit=rows(c,"SELECT * FROM audit ORDER BY id DESC") if r=="Administrator" else [],
            mail=rows(c,"SELECT m.* FROM mail m LEFT JOIN orders o ON o.id=m.order_id WHERE (?!='Operator' OR m.owner=?) AND (o.archived IS NULL OR o.archived=0 OR ?='Administrator') ORDER BY m.id DESC",args),
            messages=rows(c,"SELECT m.* FROM messages m JOIN orders o ON o.id=m.order_id WHERE "+query_scope,args),
            attachments=rows(c,"SELECT a.id,a.order_id,a.name FROM attachments a JOIN orders o ON o.id=a.order_id WHERE "+query_scope,args),
        )


def require_role(r, *allowed):
    if r not in allowed:
        bad("Role not authorized", 403)


def submit_order(c, o, actor):
    # Reprice at the time of submission using approved terms, then freeze the snapshot.
    x = risk(c, o["customer"])
    t = active_terms(c, o["customer"])
    amount = price(o["base"], t["markup"], o["payment"])
    total = amount * o["qty"]
    status = "Submitted" if x["fresh"] and total <= x["available"] else "Intelligence Review"
    c.execute("UPDATE orders SET price=?,total=?,markup=?,terms_version=?,status=? WHERE id=?",
              (amount,total,t["markup"],t["id"],status,o["id"]))
    mail(c, actor, "Order submitted", f"Order {o['id']}: {status}",o["id"])
    audit(c, actor, "submit", "order", o["id"], status)
    return {"ok":True, "id":o["id"], "status":status}


@app.post("/api/action")
def action(req: Request, p: dict):
    a = string(p,"action",40,required=True)
    note = string(p,"note",1000)
    with session(req) as (s, actor, r), db(s) as c:
        if c.execute("SELECT COUNT(*) FROM audit").fetchone()[0] >= 500:
            bad("Demo action limit; start a new session",429)
        if a == "draft":
            require_role(r,"Operator")
            customer = integer(p,"customer")
            qty = integer(p,"qty")
            base = integer(p,"base")
            product = string(p,"product",40,required=True)
            payment = string(p,"payment",40,required=True)
            request_id = string(p,"request_id",80,required=True)
            if product not in PRODUCTS or not re.fullmatch(r"[A-Za-z0-9_-]{8,80}",request_id):
                bad("Invalid product or request ID")
            fingerprint = hashlib.sha256(json.dumps([customer,product,qty,base,payment,note],ensure_ascii=False).encode()).hexdigest()
            existing = c.execute("SELECT * FROM orders WHERE owner=? AND request_id=?",(actor,request_id)).fetchone()
            if existing:
                if existing["fingerprint"] != fingerprint:
                    bad("Request ID already used for different input",409)
                return {"ok":True,"id":existing["id"],"status":existing["status"],"replayed":True}
            x = risk(c,customer)
            t = active_terms(c,customer)
            unit = price(base,t["markup"],payment)
            i = c.execute("INSERT INTO orders(customer,product,qty,price,total,status,note,owner,payment,base,vat,finance,markup,terms_version,request_id,fingerprint) VALUES(?,?,?,?,?,'Draft',?,?,?,?,?,?,?,?,?,?)",
                          (customer,product,qty,unit,unit*qty,note,actor,payment,base,2000,PAYMENTS[payment],t["markup"],t["id"],request_id,fingerprint)).lastrowid
            audit(c,actor,"draft","order",i)
            return {"ok":True,"id":i,"status":"Draft"}
        if a in ("submit","approve","reject","hold","resolve","withdraw","archive","restore","message","attach"):
            i = integer(p,"id")
            o = find_order(c,i,r,actor)
            if o["archived"] and a not in ("archive","restore"):
                bad("Archived order",409)
            if a == "submit":
                require_role(r,"Operator")
                if o["status"] != "Draft":
                    bad("Only a draft can be submitted",409)
                return submit_order(c,o,actor)
            if a in ("archive","restore"):
                require_role(r,"Administrator")
                if a == "archive" and o["status"] not in ("Approved","Rejected","Withdrawn"):
                    bad("Only completed orders can be archived",409)
                c.execute("UPDATE orders SET archived=? WHERE id=?",(int(a=="archive"),i))
            elif a == "attach":
                raw_data = string(p,"data",267000,required=True)
                name = string(p,"name",100,required=True)
                try:
                    raw = base64.b64decode(raw_data,validate=True)
                    raw.decode("utf-8")
                except (ValueError,UnicodeError):
                    bad("Attachment must be valid UTF-8 text")
                if not name.lower().endswith(".txt") or len(raw)>200000 or not raw:
                    bad("Only synthetic TXT files up to 200 KB")
                if c.execute("SELECT COUNT(*) FROM attachments").fetchone()[0]>=20:
                    bad("Attachment limit reached",429)
                c.execute("INSERT INTO attachments(order_id,name,data) VALUES(?,?,?)",(i,name,raw_data))
            elif a == "message":
                if not note.strip():
                    bad("Message required")
                c.execute("INSERT INTO messages(order_id,actor,body) VALUES(?,?,?)",(i,actor,note))
            else:
                rules = {
                    "approve":("Approver",("Submitted",),"Approved"),
                    "reject":("Approver",("Submitted","Intelligence Review","Held"),"Rejected"),
                    "hold":("Analyst",("Intelligence Review",),"Held"),
                    "resolve":("Analyst",("Intelligence Review","Held"),"Submitted"),
                    "withdraw":("Operator",("Draft","Submitted","Intelligence Review","Held"),"Withdrawn"),
                }
                rr, allowed, new = rules[a]
                require_role(r,rr)
                if o["status"] not in allowed:
                    bad("Invalid transition",409)
                if a in ("reject","hold","resolve") and not note.strip():
                    bad("Reason required")
                if a in ("approve","resolve"):
                    x = risk(c,o["customer"])
                    if not x["fresh"] or x["available"] < 0:
                        if a == "approve":
                            c.execute("UPDATE orders SET status='Intelligence Review' WHERE id=?",(i,))
                            mail(c,o["owner"],"Review required",f"Order {i}: fresh exposure and available credit required",i)
                            audit(c,actor,"route_review","order",i,"Exposure stale or insufficient")
                            return {"ok":True,"id":i,"status":"Intelligence Review","message":"Routed to review; exposure stale or insufficient."}
                        bad("Refresh exposure and clear credit before resolution",409)
                c.execute("UPDATE orders SET status=?,note=? WHERE id=?",(new,note,i))
                mail(c,o["owner"],"Order decision",f"Order {i}: {new}; {note}",i)
            audit(c,actor,a,"order",i,note)
            return {"ok":True,"id":i}
        if a == "propose":
            require_role(r,"Operator")
            customer = integer(p,"customer")
            markup = integer(p,"markup",0,10000)
            risk(c,customer)
            i = c.execute("INSERT INTO terms(customer,markup,status,owner) VALUES(?,?,'Pending',?)",(customer,markup,actor)).lastrowid
            audit(c,actor,a,"terms",i)
        elif a in ("terms_approve","terms_reject"):
            require_role(r,"Approver")
            i = integer(p,"id")
            t = c.execute("SELECT * FROM terms WHERE id=? AND status='Pending'",(i,)).fetchone()
            if not t:
                bad("Revision not pending",409)
            c.execute("UPDATE terms SET status=? WHERE id=?",("Approved" if a=="terms_approve" else "Rejected",i))
            if a=="terms_approve":
                c.execute("UPDATE customers SET markup=? WHERE id=?",(t["markup"],t["customer"]))
                # Earlier approvals remain immutable historical versions; active version
                # is the most recently approved revision, not the largest proposal ID.
                # Mark superseded approvals so out-of-order proposals cannot win.
                c.execute("UPDATE terms SET status='Superseded' WHERE customer=? AND status='Approved' AND id!=?",(t["customer"],i))
            audit(c,actor,a,"terms",i)
        elif a == "price_mail":
            require_role(r,"Operator","Approver")
            i = integer(p,"customer")
            x = risk(c,i)
            base = integer(p,"base",default=2000)
            mail(c,actor,"Approved commercial price terms",f"{x['name']} | Reference {base/100:.2f} CU | "+"; ".join(f"{k}: {price(base,x['markup'],k)/100:.2f} CU" for k in PAYMENTS))
            audit(c,actor,a,"customer",i)
        elif a == "refresh":
            require_role(r,"Analyst","Administrator")
            with closing(sqlite3.connect(DATA/f"{s}.erp.sqlite")) as e:
                records = e.execute(ERP_QUERY).fetchall()
            expected = {x["id"] for x in rows(c,"SELECT id FROM customers")}
            if {x[0] for x in records} != expected or any(None in x for x in records):
                bad("Incomplete ERP snapshot",409)
            for customer,credit,debt,checks in records:
                c.execute("UPDATE customers SET credit=?,debt=?,checks=? WHERE id=?",(credit,debt,checks,customer))
            c.execute("UPDATE settings SET value=? WHERE key='erp_refresh'",(utc_now(),))
            audit(c,actor,a)
        elif a == "backup":
            require_role(r,"Administrator")
            target = DATA/f"{s}.backup.json"
            target.write_text(json.dumps({t:rows(c,"SELECT * FROM "+t) for t in BACKUP_TABLES}))
            audit(c,actor,a)
        elif a == "recover":
            require_role(r,"Administrator")
            target = DATA/f"{s}.backup.json"
            if not target.exists():
                bad("No backup",404)
            snapshot = json.loads(target.read_text())
            # Reverse dependency order for deletion; insert parent rows first.
            for t in reversed(BACKUP_TABLES):
                c.execute("DELETE FROM "+t)
            for t in BACKUP_TABLES:
                for item in snapshot[t]:
                    c.execute("INSERT INTO "+t+" ("+",".join(item)+") VALUES ("+",".join("?" for _ in item)+")",tuple(item.values()))
            audit(c,actor,a, event="Snapshot restored; audit preserved")
        else:
            bad("Unknown action")
        return {"ok":True}


BACKUP_TABLES = ("customers","terms","orders","mail","messages","attachments","settings")
ERP_QUERY = """SELECT customer,
 SUM(CASE WHEN kind='credit' THEN amount END),
 SUM(CASE WHEN kind='debt' THEN amount END),
 SUM(CASE WHEN kind='checks' THEN amount END)
 FROM ledger GROUP BY customer"""


@app.get("/api/attachment/{i}")
def attachment(i:int,req:Request):
    with session(req) as (s,actor,r), db(s) as c:
        a = c.execute("SELECT a.* FROM attachments a JOIN orders o ON o.id=a.order_id WHERE a.id=? AND (?!='Operator' OR o.owner=?) AND (o.archived=0 OR ?='Administrator')",(i,r,actor,r)).fetchone()
        if not a:
            bad("Not found",404)
        return Response(base64.b64decode(a["data"]),media_type="application/octet-stream",headers={"Content-Disposition":'attachment; filename="demo-document.txt"'})


@app.get("/health")
def health():
    return {"status":"ok","environment":"synthetic","version":"1.1"}
