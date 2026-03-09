# 🔗 DICOM to FHIR Mapping

This page documents how clinical imaging data (DICOM) is mapped to healthcare interoperability standards (FHIR).

## Overview
Mapping is the process of translating tags from a DICOM dataset into a FHIR resource (typically `ImagingStudy`).

## Tag Mapping Table

| DICOM Tag | Description | FHIR Field | Logic |
| :--- | :--- | :--- | :--- |
| (0010, 0010) | Patient Name | `Patient.name` | Mapping `Family^Given` to FHIR structure |
| (0010, 0020) | Patient ID | `Patient.identifier` | MRN Cross-linking |
| (0020, 000D) | Study Instance UID | `ImagingStudy.identifier` | Used as the unique OID |
| (0008, 0060) | Modality | `ImagingStudy.series.modality` | CT, MR, DX, etc. |

## Implementation
We use the `integration.py` script to automate this extraction and generation.

```python
import pydicom
from fhir.resources.imagingstudy import ImagingStudy

# Read the Medical Image
ds = pydicom.dcmread("image.dcm")

# Initialize FHIR Resource (Strict Validation)
study = ImagingStudy(
    status="available",
    subject={"reference": f"Patient/{ds.PatientID}"}
)

# Map the Study UID
study.identifier = [{"system": "urn:dicom:uid", "value": f"urn:oid:{ds.StudyInstanceUID}"}]

print(study.json(indent=2))
```
