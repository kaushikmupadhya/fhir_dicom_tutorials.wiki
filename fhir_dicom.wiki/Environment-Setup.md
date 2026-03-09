# 🛠️ Environment Setup

To run the tutorials in this repository, follow these steps to ensure a clean, isolated environment.

## 1. Create the Virtual Environment
We use `venv` to prevent dependency conflicts.
```bash
python3 -m venv fhirdicomvenv
```

## 2. Activate the Environment
On macOS or Linux:
```bash
source fhirdicomvenv/bin/activate
```

## 3. Install Dependencies
```bash
pip install fhir.resources pydicom pydicom-data pillow numpy matplotlib requests
```

## 4. Verify Installation
Run the tutorials:
```bash
python3 fhir_basics.py
python3 dicom_basics.py
python3 integration.py
```
