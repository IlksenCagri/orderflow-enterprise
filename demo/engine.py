"""Synthetic OrderFlow prototype. No production integrations."""
from decimal import Decimal, ROUND_HALF_UP
from dataclasses import dataclass, field

def money(x):
    return Decimal(str(x)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

@dataclass
class Order:
    id: int
    quantity: int
    unit_price: Decimal
    status: str = "Draft"
    audit: list = field(default_factory=list)
    @property
    def total(self):
        return money(self.quantity * self.unit_price)

class Engine:
    def __init__(self, limit=10000, exposure=2000):
        self.limit, self.exposure = money(limit), money(exposure)
        self.orders = []
    def draft(self, quantity, base, markup):
        if type(quantity) is not int or quantity <= 0:
            raise ValueError("Positive integer quantity required")
        b, m = Decimal(str(base)), Decimal(str(markup))
        if not b.is_finite() or not m.is_finite() or b <= 0 or m < 0:
            raise ValueError("Invalid price inputs")
        o = Order(len(self.orders)+1, quantity, money(b*(1+m)))
        self.orders.append(o)
        return o
    def available(self):
        return self.limit-self.exposure-sum((o.total for o in self.orders if o.status in ("Submitted","Approved")), Decimal(0))
    def submit(self,o):
        if o not in self.orders or o.status != "Draft":
            raise ValueError("Invalid transition")
        o.status = "Submitted" if o.total <= self.available() else "Review Required"
        o.audit.append(("operator",o.status))
    def decide(self,o,role,approve,reason=""):
        if role != "approver":
            raise PermissionError("Approver required")
        if o not in self.orders or o.status not in ("Submitted","Review Required"):
            raise ValueError("Invalid transition")
        if approve and o.status != "Submitted":
            raise ValueError("Resolve exposure before approval")
        if not approve and not reason.strip():
            raise ValueError("Rejection reason required")
        o.status = "Approved" if approve else "Rejected"
        o.audit.append((role,o.status,reason))
