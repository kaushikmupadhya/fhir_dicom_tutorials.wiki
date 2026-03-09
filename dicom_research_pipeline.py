import pydicom
import numpy as np
import os
import hashlib

def pseudonymize_id(original_id, secret_salt="MEDICAL_RESEARCH_SALT"):
    """
    Creates a secure, consistent pseudonym for a Patient ID.
    Industrial Practice: Hash + Salt.
    """
    hash_object = hashlib.sha256((original_id + secret_salt).encode())
    return f"SUBJ_{hash_object.hexdigest()[:8].upper()}"

def anonymize_dicom(input_path, output_path):
    """
    Strips PHI from DICOM tags and masks pixels (Debranding).
    """
    if not os.path.exists(input_path):
        print(f"[ERROR] Input file {input_path} not found.")
        return

    ds = pydicom.dcmread(input_path)
    
    # 1. Pseudonymization (ID Mapping)
    original_id = getattr(ds, "PatientID", "UNKNOWN")
    pseudo_id = pseudonymize_id(original_id)
    
    print(f"--- Transforming Record ---")
    print(f"Original ID: {original_id}")
    print(f"Pseudonymized ID: {pseudo_id}")

    # 2. Tag Anonymization (Clearing PHI)
    ds.PatientName = "ANONYMOUS^PATIENT"
    ds.PatientID = pseudo_id
    ds.PatientBirthDate = "19000101"
    ds.PatientSex = "O"
    ds.InstitutionName = "RESEARCH_Silo"
    
    # Remove potentially sensitive private tags
    ds.remove_private_tags()

    # 3. Debranding (Pixel Masking)
    # Industrial Tip: Often text is burned into the top-left or top-right.
    # We will mask a 50x150 area in the top left as a demonstration of "Debranding".
    if hasattr(ds, "pixel_array"):
        pixel_data = ds.pixel_array.copy()
        
        # Masking the top-left corner (0:50, 0:150)
        # We set it to 0 (blacking it out)
        pixel_data[0:50, 0:150] = 0
        
        # Write the modified pixels back
        ds.PixelData = pixel_data.tobytes()
        print("[SUCCESS] Debranding applied: Top-left text overlay masked.")

    # Save the research-ready file
    ds.save_as(output_path)
    print(f"[SUCCESS] Research-ready DICOM saved to: {output_path}")

if __name__ == "__main__":
    # Ensure output directory exists
    os.makedirs("research_output", exist_ok=True)
    
    # Test with our existing CT
    anonymize_dicom("examples/sample_ct.dcm", "research_output/research_ct.dcm")
