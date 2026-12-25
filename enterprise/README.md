# OrderFlow Enterprise 1.1
Independent English-language portfolio demonstration using fictional data only. Public demo account switching is intentional; it is not production authentication. Role checks and order ownership are enforced within an isolated visitor workspace. Operator 2 cannot access Operator 1's orders, messages, attachments or order-related outbox.

## Run
Install the dependencies with `python -m pip install -r requirements.txt`. Start with `python -m uvicorn app:app --host 127.0.0.1 --port 8503`. Windows users may also run START_DEMO.ps1.

## Workflow and assumptions
Save a draft with a product, then submit from Order History. Approved terms are applied at submission and the numeric price inputs and terms version are retained. Pricing uses CU (illustrative currency units), synthetic tax and financing rates. A snapshot older than 15 minutes or insufficient available group credit requires review. Analyst/Administrator can refresh the synthetic ERP ledger. The public roles share a synthetic review queue; no department assignment or real identity management.

## Cloud
Render extracts the release ZIP at build. Use one Uvicorn worker (sessions are process-local), with `/health` as the health endpoint. Sessions expire one hour after creation; data is temporary and disappears on restart. Use synthetic TXT attachments only (200 KB, 20 per workspace). JSON backup/restore is per visitor, preserves the audit trail, excludes the synthetic ERP ledger and replaces business records. The mail outbox never sends externally.

## Tests
`python -m unittest -v test_app` (requires httpx). See TEST_RESULTS.txt for the captured local regression result. Full browser acceptance, load testing, independent security review and production sign-off are outside the local suite.
