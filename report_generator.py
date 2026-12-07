import csv
import html
import os
from datetime import datetime

REPORT_DIR = os.path.join(os.path.dirname(__file__), "reports")

class ReportGenerator:
    def export(self, records):
        os.makedirs(REPORT_DIR, exist_ok=True)
        stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        csv_path = os.path.join(REPORT_DIR, f"retaining_wall_qc_{stamp}.csv")
        html_path = os.path.join(REPORT_DIR, f"retaining_wall_qc_{stamp}.html")
        fields = list(records[0].keys())

        with open(csv_path, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=fields)
            writer.writeheader()
            writer.writerows(records)

        headings = "".join(f"<th>{html.escape(k.replace('_', ' ').title())}</th>" for k in fields)
        rows = []
        for record in records:
            cells = "".join(f"<td>{html.escape(str(record.get(k, '')))}</td>" for k in fields)
            rows.append(f"<tr>{cells}</tr>")

        page = f"""<!doctype html>
<html><head><meta charset="utf-8"><title>Retaining Wall QC Report</title>
<style>
body{{font-family:Arial,sans-serif;margin:28px;color:#243342}}
h1{{color:#263f55}}table{{border-collapse:collapse;width:100%;font-size:12px}}
th,td{{border:1px solid #bbb;padding:7px;text-align:left;vertical-align:top}}
th{{background:#e8eef3}}tr:nth-child(even){{background:#f7f9fb}}
</style></head><body>
<h1>Retaining Wall Construction QC Report</h1>
<p>Generated: {datetime.now().isoformat(timespec='seconds')}</p>
<p>Records: {len(records)}</p>
<table><thead><tr>{headings}</tr></thead><tbody>{''.join(rows)}</tbody></table>
</body></html>"""
        with open(html_path, "w", encoding="utf-8") as file:
            file.write(page)
        return csv_path, html_path
