from models import build_record
from storage import load_records, save_records

class RetainingWallQCManager:
    def __init__(self):
        self.records = load_records()

    def add_record(self, data):
        record = build_record(data)
        self.records.append(record)
        save_records(self.records)
        return record

    def list_records(self):
        return list(self.records)

    def project_summary(self, project):
        selected = [r for r in self.records if r["project"].strip().lower() == project.strip().lower()]
        if not selected:
            return None
        return {
            "total_records": len(selected),
            "accepted": sum(r["inspection_result"] == "Accepted" for r in selected),
            "deficient": sum(r["inspection_result"] == "Deficient" for r in selected),
            "pending_review": sum(r["inspection_result"] == "Pending Review" for r in selected),
            "corrective_action_open": sum(r["status"] == "Corrective Action" for r in selected),
            "high_or_critical_severity": sum(r["severity"] in ("High", "Critical") for r in selected),
            "wall_ids": ", ".join(sorted({r["wall_id"] for r in selected})),
        }
