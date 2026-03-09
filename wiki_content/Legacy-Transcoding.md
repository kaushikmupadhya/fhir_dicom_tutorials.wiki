# 🔄 Legacy Transcoding: HL7 v2 to FHIR

In a hospital environment, data often exists in the legacy HL7 v2 (Pipe-delimited) format. This page explains how to transcode this data into modern FHIR resources.

## What is HL7 v2?
HL7 v2 is a text-based, delimiter-heavy standard (ER7). A typical patient record resides in the **PID** (Patient Identification) segment.

### Sample HL7 PID Segment
```text
PID|1||12345^^^MRN||DOE^JOHN^||19750515|M|||123 MAIN ST^^SPRINGFIELD^IL^62704
```

## Mapping Logic

| HL7 Field | Description | FHIR Path |
| :--- | :--- | :--- |
| PID-3.1 | Patient ID | `Patient.identifier.value` |
| PID-5.1 | Family Name | `Patient.name.family` |
| PID-5.2 | Given Name | `Patient.name.given` |
| PID-7 | Date of Birth | `Patient.birthDate` |
| PID-8 | Gender | `Patient.gender` |

## Code Implementation
See `hl7_transcoder.py` for the full implementation using Python.

```python
# Extracting Gender
mapping = {"M": "male", "F": "female", "O": "other", "U": "unknown"}
patient.gender = mapping.get(hl7_sex, "unknown")
```
