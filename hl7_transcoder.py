import json
from fhir.resources.patient import Patient
from fhir.resources.humanname import HumanName
from fhir.resources.identifier import Identifier

def hl7_v2_to_fhir_patient(hl7_message):
    """
    Transcodes a subset of an HL7 v2.x PID segment into a FHIR Patient resource.
    Format: ER7 (Pipe-delimited)
    """
    lines = hl7_message.strip().split('\n')
    pid_segment = ""
    
    for line in lines:
        if line.startswith("PID"):
            pid_segment = line
            break
    
    if not pid_segment:
        print("[ERROR] No PID segment found in HL7 message.")
        return None

    # HL7 segments are pipe-delimited (|)
    # PID-3: Patient ID List
    # PID-5: Patient Name (Family^Given)
    # PID-7: Date/Time of Birth (YYYYMMDD)
    # PID-8: Administrative Sex (M/F/O/U)
    
    fields = pid_segment.split('|')
    
    # 1. Create FHIR Patient
    patient = Patient()
    
    # 2. Map Identifier (PID-3)
    if len(fields) > 3:
        raw_id = fields[3].split('^')[0] # Get the ID component
        identifier = Identifier()
        identifier.value = raw_id
        identifier.system = "http://hospital.example.org/patients"
        patient.identifier = [identifier]
    
    # 3. Map Name (PID-5)
    if len(fields) > 5:
        name_parts = fields[5].split('^')
        name = HumanName()
        if len(name_parts) > 0:
            name.family = name_parts[0]
        if len(name_parts) > 1:
            name.given = [name_parts[1]]
        patient.name = [name]
    
    # 4. Map Gender (PID-8)
    if len(fields) > 8:
        hl7_sex = fields[8].upper()
        mapping = {"M": "male", "F": "female", "O": "other", "U": "unknown"}
        patient.gender = mapping.get(hl7_sex, "unknown")
    
    # 5. Map BirthDate (PID-7)
    if len(fields) > 7:
        raw_dob = fields[7] # e.g., 19800101
        if len(raw_dob) >= 8:
            formatted_dob = f"{raw_dob[0:4]}-{raw_dob[4:6]}-{raw_dob[6:8]}"
            patient.birthDate = formatted_dob

    return patient

if __name__ == "__main__":
    # Sample Industrial HL7 v2 Message (MSH and PID segments)
    sample_hl7 = (
        "MSH|^~\\&|SENDING_APP|SENDING_FACILITY|RECEIVING_APP|RECEIVING_FACILITY|202310101200||ADT^A01|123|P|2.3\n"
        "PID|1||12345^^^MRN||DOE^JOHN^||19750515|M|||123 MAIN ST^^SPRINGFIELD^IL^62704"
    )

    print("--- Original HL7 v2 Message ---")
    print(sample_hl7)
    
    print("\n--- Transcoding to FHIR ---")
    fhir_patient = hl7_v2_to_fhir_patient(sample_hl7)
    
    if fhir_patient:
        print(fhir_patient.json(indent=2))
        
        # Save output for verification
        with open("examples/transcoded_patient_hl7.json", "w") as f:
            f.write(fhir_patient.json(indent=2))
            print("\n[SUCCESS] Transcoded FHIR JSON saved to examples/transcoded_patient_hl7.json")
