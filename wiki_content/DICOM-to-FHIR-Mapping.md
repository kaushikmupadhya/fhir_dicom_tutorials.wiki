# 🔗 DICOM to FHIR Mapping

Technical guide for linking clinical systems.

## Mapping Core IDs

| Source (DICOM) | Target (FHIR) |
| :--- | :--- |
| StudyInstanceUID | `ImagingStudy.identifier` |
| PatientID | `ImagingStudy.subject.reference` |
| Modality | `ImagingStudy.series.modality` |

## Validation Fix
In strict FHIR libraries, ensure you initialize with the `subject` reference:
```python
study = ImagingStudy(
    status="available",
    subject={"reference": f"Patient/{ds.PatientID}"}
)
```
