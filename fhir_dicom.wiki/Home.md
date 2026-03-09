# 🏥 FHIR & DICOM Tutorials Wiki

Welcome! This project explores the intersection of medical imaging (DICOM) and healthcare interoperability (HL7 FHIR).

## 🚀 Project Roadmap
- [x] Setup: Python environment & Industrial workflow.
- [x] Part 1: FHIR Resources & JSON Transcoding.
- [x] Part 2: DICOM Tags & Multimodal Data (CT/MRI).
- [x] Part 3: DICOM Transcoding (Transfer Syntax).
- [x] Part 4: Integration (DICOM to FHIR Mapping).
- [ ] Part 5: Production Deployment (FHIR Server integration).

---

## 📂 Key Concepts
### DICOM to FHIR Mapping
To link imaging to a patient record, we map attributes as follows:

| DICOM Attribute | Tag | FHIR Resource Path | Purpose |
| :--- | :--- | :--- | :--- |
| Patient Name | (0010,0010) | `Patient.name` | Identity |
| Patient ID | (0010,0020) | `Patient.identifier` | Link |
| Study Instance UID | (0020,000D) | `ImagingStudy.identifier` | Unique Link |
| Modality | (0008,0060) | `ImagingStudy.modality` | Device Type (MR/CT) |

### Environment Setup
- **Python:** 3.10+
- **Venv:** `fhirdicomvenv`
- **Key Libraries:** `pydicom`, `fhir.resources`, `numpy`, `matplotlib`

---

## 🛡️ Data Privacy (Anonymization)
**Warning:** Ensure no Protected Health Information (PHI) is uploaded. 
Always use an anonymizer before committing any real `.dcm` files to the repository.
