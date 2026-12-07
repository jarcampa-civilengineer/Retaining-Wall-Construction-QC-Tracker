# Retaining Wall Construction QC Tracker

A modular Python command-line tool for recording quality-control inspections during retaining wall construction.

## Features
- Log inspections by project, wall ID, location/station, date, and construction stage.
- Track excavation, bearing surface, leveling pad, footing, reinforcement, formwork, concrete placement, wall alignment, drainage, waterproofing, backfill, and compaction.
- Record drawing/specification references, observations, measured values, acceptance criteria, photo paths, corrective actions, responsible parties, and due dates.
- Classify inspection results and flag deficient items for corrective action.
- Summarize QC records by project.
- Store records in JSON and export CSV and HTML reports.

## Project structure
```text
retaining_wall_construction_qc_tracker/
├── main.py
├── models.py
├── validators.py
├── storage.py
├── qc_manager.py
├── report_generator.py
├── data/
└── reports/
```

## Requirements
- Python 3.9 or newer
- No third-party packages required

## Run
From this directory, execute:
```bash
python main.py
```

## Suggested QC checkpoints
1. Excavation limits, subgrade condition, and bearing surface approval.
2. Foundation/leveling pad dimensions, elevation, and cleanliness.
3. Reinforcement size, spacing, cover, laps, and placement against approved drawings.
4. Formwork dimensions, line, grade, bracing, and embedded items.
5. Concrete delivery, placement, consolidation, curing, and test documentation.
6. Wall alignment, batter, top elevation, and dimensional checks.
7. Drainage aggregate, perforated pipe, outlets/weep holes, and geotextile installation.
8. Waterproofing/protection, backfill lifts, moisture conditioning, and compaction testing.

## Engineering note
This tracker is a documentation and workflow aid, not a retaining-wall design or structural adequacy calculator. It does not verify global stability, sliding, overturning, bearing capacity, settlement, reinforcement design, drainage capacity, or code compliance. Acceptance criteria must come from approved project drawings, specifications, geotechnical recommendations, applicable standards, and the engineer of record. Field measurements and tests must be performed by qualified personnel using appropriate calibrated equipment.
