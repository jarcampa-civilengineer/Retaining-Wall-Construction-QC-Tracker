from validators import prompt_text, prompt_float, prompt_date, prompt_choice
from qc_manager import RetainingWallQCManager
from report_generator import ReportGenerator

def main():
    manager = RetainingWallQCManager()
    reports = ReportGenerator()
    while True:
        print("\n=== RETAINING WALL CONSTRUCTION QC TRACKER ===")
        print("1. Add QC inspection record")
        print("2. List inspection records")
        print("3. View project/area summary")
        print("4. Export CSV and HTML reports")
        print("5. Exit")
        choice = input("Select an option: ").strip()

        if choice == "1":
            record = {
                "project": prompt_text("Project name: "),
                "wall_id": prompt_text("Wall ID / station range: "),
                "location": prompt_text("Location / grid / station: "),
                "inspection_date": prompt_date("Inspection date (YYYY-MM-DD): "),
                "inspection_stage": prompt_choice("Stage", ["Excavation", "Foundation", "Reinforcement", "Formwork", "Drainage", "Backfill", "Final"]),
                "work_item": prompt_choice("Work item", ["Subgrade", "Bearing surface", "Leveling pad", "Concrete footing", "Reinforcement", "Formwork", "Concrete placement", "Wall alignment", "Drainage aggregate", "Geotextile", "Weep holes", "Waterproofing", "Backfill", "Compaction", "Other"]),
                "drawing_spec_ref": prompt_text("Drawing / specification reference: ", allow_blank=True),
                "inspection_result": prompt_choice("Result", ["Accepted", "Deficient", "Pending Review", "Not Applicable"]),
                "severity": prompt_choice("Severity", ["Low", "Medium", "High", "Critical"]),
                "observation": prompt_text("Observation / inspection notes: ", allow_blank=True),
                "corrective_action": prompt_text("Required corrective action: ", allow_blank=True),
                "responsible_party": prompt_text("Responsible party: ", allow_blank=True),
                "due_date": prompt_date("Due date (YYYY-MM-DD, or same day): "),
                "reinspection_required": prompt_choice("Reinspection required", ["Yes", "No"]),
                "measured_value": prompt_text("Measured value / units (optional): ", allow_blank=True),
                "acceptance_criteria": prompt_text("Acceptance criteria / reference (optional): ", allow_blank=True),
                "photo_path": prompt_text("Photo file path (optional): ", allow_blank=True),
            }
            saved = manager.add_record(record)
            print(f"Record {saved['record_id']} saved. Status: {saved['status']}")

        elif choice == "2":
            records = manager.list_records()
            if not records:
                print("No inspection records found.")
            for r in records:
                print(f"{r['record_id']} | {r['wall_id']} | {r['work_item']} | {r['inspection_result']} | {r['status']} | {r['inspection_date']}")

        elif choice == "3":
            project = prompt_text("Project name: ")
            summary = manager.project_summary(project)
            if not summary:
                print("No records found for that project.")
            else:
                print(f"\nProject: {project}")
                for key, value in summary.items():
                    print(f"{key.replace('_', ' ').title()}: {value}")

        elif choice == "4":
            records = manager.list_records()
            if not records:
                print("No data to export.")
            else:
                csv_path, html_path = reports.export(records)
                print(f"Reports created:\n{csv_path}\n{html_path}")

        elif choice == "5":
            print("Goodbye.")
            break
        else:
            print("Invalid option. Select 1-5.")

if __name__ == "__main__":
    main()
