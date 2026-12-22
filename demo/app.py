import streamlit as st
from engine import Engine
st.set_page_config(page_title="OrderFlow",layout="wide")
st.title("OrderFlow | Enterprise Order Management")
st.caption("Synthetic portfolio prototype • session-only data • simulated roles")
if "engine" not in st.session_state:
    st.session_state.engine=Engine()
e=st.session_state.engine
st.metric("Available credit (demo currency)",str(e.available()))
with st.form("draft"):
    qty=st.number_input("Quantity",min_value=1,value=100,step=1)
    base=st.number_input("Base unit price",min_value=0.01,value=20.0)
    markup=st.number_input("Markup (%)",min_value=0.0,value=5.0)
    if st.form_submit_button("Create and submit order"):
        try:
            o=e.draft(qty,base,str(markup/100))
            e.submit(o)
            st.success(f"Order {o.id}: {o.status}")
        except ValueError as exc:
            st.error(str(exc))
st.subheader("Order history")
st.dataframe([dict(ID=o.id,Quantity=o.quantity,Price=str(o.unit_price),Total=str(o.total),Status=o.status) for o in e.orders])
pending=[o for o in e.orders if o.status in ("Submitted","Review Required")]
if pending:
    st.subheader("Simulated approver")
    oid=st.selectbox("Order",[o.id for o in pending])
    o=next(o for o in pending if o.id==oid)
    reason=st.text_input("Decision reason")
    a,b=st.columns(2)
    for col,approve,label in [(a,True,"Approve"),(b,False,"Reject")]:
        if col.button(label):
            try:
                e.decide(o,"approver",approve,reason)
                st.rerun()
            except ValueError as exc:
                st.error(str(exc))
st.subheader("Decision log")
for o in e.orders:
    st.write(o.id,o.audit)
