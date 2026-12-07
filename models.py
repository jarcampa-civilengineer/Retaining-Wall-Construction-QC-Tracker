from datetime import datetime
import uuid

def build_record(data):
    result = data["inspection_result"]
    action_needed = result == "Deficient"
    status = "Corrective Action" if action_needed else (
        "Pending Review" if result == "Pending Review" else
        "Closed" if result in ("Accepted", "Not Applicable") else "Open"
    )
    return {
        "record_id": str(uuid.uuid4())[:8].upper(),
        **data,
        "status": status,
        "created_at": datetime.now().isoformat(timespec="seconds"),
    }
