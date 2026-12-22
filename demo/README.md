# OrderFlow prototype

Run from the repository root:

```sh
pip install -r demo/requirements.txt
streamlit run demo/app.py
```

Run tests: `cd demo && python -m unittest -v`.

Synthetic single-session prototype. Pricing uses illustrative base price plus markup, rounded to cents. Submitted and approved orders reserve credit; rejection releases it. Review-required orders cannot be approved. Role selection is simulated, not authentication. No persistence, timestamps, ERP, email, terms approval, withdrawal or concurrent transaction protection yet. Tests are supplied but execution has not been verified. Not production-ready.
