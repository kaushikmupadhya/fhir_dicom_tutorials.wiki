# 🛠️ Environment Setup

Standard industrial setup for healthcare data engineering.

## 1. Virtual Environment
```bash
python3 -m venv fhirdicomvenv
source fhirdicomvenv/bin/activate
```

## 2. Dependencies
```bash
pip install fhir.resources pydicom pydicom-data pillow numpy matplotlib requests
```

## 3. Core Tutorial Scripts
- `fhir_basics.py`: Basic FHIR generation.
- `dicom_basics.py`: Multimodal DICOM generation.
- `integration.py`: Linking images to patient records.
- `hl7_transcoder.py`: Legacy to FHIR conversion.
- `dicom_research_pipeline.py`: Anonymization & Debranding.
