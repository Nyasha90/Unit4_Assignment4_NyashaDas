# Capstone Project 3 — Digital Forensic Investigation using FTK / Autopsy

This is a project framework for the supplied assignment. It includes scripts, evidence-handling templates, an analysis checklist and report templates.

**Authenticity:** No actual NIST image has been examined and FTK/Autopsy have not been run in this package. Download an instructor-approved public forensic image, verify it, analyze it yourself, and insert genuine screenshots/findings. Do not present placeholders as real evidence.

## Structure
- `evidence/`: placeholder and working-copy location (large images are git-ignored).
- `scripts/hash_file.py`: SHA-256/SHA-1/MD5 calculator.
- `scripts/file_inventory.py`: inventory of files exported from FTK/Autopsy (not a raw image parser).
- `scripts/timeline_sort.py`: sorts analyst-entered events.
- `reports/`: five-page PDF template, editable DOCX, findings and custody registers.
- `tool_notes/`: workflow checklist and public sample-image source.
- `.github/workflows/`: basic validation.

## Start
1. Read `tool_notes/analysis_checklist.md`.
2. Choose a dataset from https://cfreds.nist.gov/ and read its documentation/terms.
3. Record exact dataset name, URL, download date, file size and publisher hash (if supplied).
4. Hash the downloaded image:
   `python scripts/hash_file.py /path/to/image.E01`
5. Preserve the original; analyze a verified working copy in Autopsy or FTK Imager.
6. Export relevant artifacts to a separate folder and inventory them:
   `python scripts/file_inventory.py /path/to/exported_artifacts`
7. Add actual timeline events to `reports/timeline.csv`, then run:
   `python scripts/timeline_sort.py reports/timeline.csv`
8. Complete the report template (maximum five pages) and add genuine screenshots/tool logs.

**Interpretation caution:** A USB connection or file-access timestamp alone does not prove that data was copied or leaked. Report alternative explanations and limitations.
