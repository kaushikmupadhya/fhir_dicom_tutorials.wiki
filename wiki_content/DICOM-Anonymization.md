# 🛡️ DICOM Anonymization & Research

Clinical research requires strictly removing Protected Health Information (PHI) from medical images. This process involves three core industrial techniques.

## 1. Tag Anonymization
Clearing or modifying metadata tags that contain identity information (PatientName, PatientID, etc.).

## 2. Pseudonymization
Replacing the real Patient ID with a secure, consistent lookup key (e.g., `SUBJ_1EF31FC9`). We use **Hash + Salt** to ensure the same patient always gets the same Subject ID without revealing their identity.

## 3. Debranding (Pixel Masking)
Text is often "burned" directly into image pixels (especially in Ultrasound). Debranding involves identifying the text area and masking it (setting pixels to 0/black).

### Example: Masking Top-Left Corner
```python
pixel_data = ds.pixel_array.copy()
pixel_data[0:50, 0:150] = 0 # Black out text overlay
ds.PixelData = pixel_data.tobytes()
```

## Verification
You can find the research-ready output in the `research_output/` directory after running `dicom_research_pipeline.py`.
