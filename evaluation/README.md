# Paired task timing capture and CSV export (FR-13 / TC-13)

The separate evaluation tool uses Python's standard library. It records elapsed seconds for preparation or retrieval in matched manual and portal tasks, using random pair IDs, enumerated labels and no personal or company details. Logs default to a private user-home folder. This is a prospective evidence-capture tool; its test fixtures are NOT historical measurements.

```sh
cd evaluation
python timing_capture.py new-pair
# Use the same random UUID printed above for both matched tasks.
python timing_capture.py capture --pair YOUR_UUID --task preparation --method manual
python timing_capture.py capture --pair YOUR_UUID --task preparation --method portal
python timing_capture.py export --output /path/to/anonymous-export.csv
python -m unittest -v test_timing_capture
```

Use `record --pair ... --task ... --method ... --seconds ...` to enter genuinely observed timings from an external stopwatch. Do not enter invented records or share an export without reviewing it. This tool does not contact the hosted demo; it can time either workflow independently. It is a single-user CLI, not a concurrent enterprise data collector. The historical owner-confirmed aggregate results are documented in [benefits analysis](../docs/16-kpi-benefits-analysis.md).
