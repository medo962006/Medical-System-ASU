#!/usr/bin/env python3
"""Seed database with test data for the Medical Lab System."""

import os

DATA_DIR = os.path.join(os.path.dirname(__file__), "data")
os.makedirs(DATA_DIR, exist_ok=True)


def write_csv(filename, rows):
    path = os.path.join(DATA_DIR, filename)
    with open(path, "w") as f:
        for row in rows:
            f.write(",".join(str(v) for v in row) + "\n")
    print(f"  Created {filename} ({len(rows)} records)")


# users.txt: id,username,password,role,active
# role: 0=patient, 1=technician, 2=admin
users = [
    (1, "alice",   "pass123", 0, 1),   # patient
    (2, "bob",     "pass123", 0, 1),   # patient
    (3, "charlie", "pass123", 0, 1),   # patient
    (4, "tech1",   "lab456",  1, 1),   # technician
    (5, "tech2",   "lab456",  1, 1),   # technician
    (6, "admin1",  "admin99", 2, 1),   # admin
]

# patients.txt: id,name,age,gender,contact,user_id,active
patients = [
    (1, "Alice Johnson",    30, 'F', "alice@email.com",        1, 1),
    (2, "Bob Smith",        45, 'M', "bob@email.com",          2, 1),
    (3, "Charlie Brown",    28, 'M', "charlie@email.com",     3, 1),
]

# lab_tests.txt: id,name,category,normal_min,normal_max,unit,active
lab_tests = [
    (1, "Complete Blood Count (CBC)",     "Blood",   4.0,  11.0, "x10^3/uL",    1),
    (2, "Hemoglobin",                     "Blood",   13.5, 17.5, "g/dL",        1),
    (3, "Blood Glucose (Fasting)",        "Blood",   70.0, 100.0,"mg/dL",       1),
    (4, "Total Cholesterol",              "Blood",   125.0,200.0,"mg/dL",       1),
    (5, "HDL Cholesterol",                "Blood",   40.0, 60.0, "mg/dL",       1),
    (6, "LDL Cholesterol",                "Blood",   0.0,  100.0,"mg/dL",       1),
    (7, "Triglycerides",                  "Blood",   0.0,  150.0,"mg/dL",       1),
    (8, "Creatinine",                     "Blood",   0.6,  1.2,  "mg/dL",       1),
    (9, "Blood Urea Nitrogen (BUN)",      "Blood",   7.0,  20.0, "mg/dL",       1),
    (10, "ALT (Liver Enzyme)",            "Blood",   7.0,  56.0, "U/L",         1),
    (11, "AST (Liver Enzyme)",            "Blood",   10.0, 40.0, "U/L",         1),
    (12, "TSH (Thyroid)",                "Blood",   0.4,  4.0,  "mIU/L",       1),
    (13, "Urinalysis - pH",              "Urine",   4.5,  8.0,  "pH",          1),
    (14, "Urinalysis - Specific Gravity", "Urine",  1.005,1.030,"",             1),
    (15, "Vitamin D (25-OH)",            "Blood",   30.0, 100.0,"ng/mL",       1),
    (16, "Vitamin B12",                   "Blood",   200.0,900.0,"pg/mL",      1),
    (17, "Iron Serum",                   "Blood",   60.0, 170.0,"ug/dL",       1),
    (18, "CRP (Inflammation Marker)",     "Blood",   0.0,  5.0,  "mg/L",        1),
    (19, "HbA1c (Diabetes)",             "Blood",   4.0,  5.6,  "%",           1),
    (20, "Sodium",                       "Blood",   136.0,145.0,"mEq/L",       1),
]

# test_results.txt: id,patient_id,test_id,value,date,technician_id,is_abnormal,active
test_results = [
    # Alice — mostly normal
    (1,  1, 1,  7.2,  "2026-04-01", 4, 0, 1),
    (2,  1, 2,  14.5, "2026-04-01", 4, 0, 1),
    (3,  1, 3,  85.0, "2026-04-01", 4, 0, 1),
    (4,  1, 4,  180.0,"2026-04-01", 4, 0, 1),
    (5,  1, 5,  55.0, "2026-04-01", 4, 0, 1),
    (6,  1, 9,  15.0, "2026-04-01", 4, 0, 1),
    # Bob — has abnormal results
    (7,  2, 1,  14.2, "2026-04-02", 4, 1, 1),  # high WBC
    (8,  2, 2,  18.9, "2026-04-02", 4, 1, 1),  # high hemoglobin
    (9,  2, 3,  145.0,"2026-04-02", 4, 1, 1),  # high glucose
    (10, 2, 4,  250.0,"2026-04-02", 4, 1, 1),  # high cholesterol
    (11, 2, 11, 65.0, "2026-04-02", 4, 1, 1),  # high AST
    (12, 2, 19, 7.2,  "2026-04-02", 4, 1, 1),  # high HbA1c
    # Charlie — mix
    (13, 3, 1,  5.1,  "2026-04-03", 5, 0, 1),
    (14, 3, 2,  15.2, "2026-04-03", 5, 0, 1),
    (15, 3, 3,  95.0, "2026-04-03", 5, 0, 1),
    (16, 3, 15, 22.0, "2026-04-03", 5, 1, 1),  # low Vitamin D
    (17, 3, 16, 180.0,"2026-04-03", 5, 1, 1),  # low B12
]

# requests.txt: id,patient_id,test_id,date,status,requested_by,active
requests = [
    (1, 1, 10, "2026-04-08", "pending",    6, 1),  # ALT for Alice — pending
    (2, 2, 10, "2026-04-08", "pending",    6, 1),  # ALT for Bob — pending
    (3, 3, 5,  "2026-04-08", "pending",    6, 1),  # HDL for Charlie — pending
    (4, 1, 1,  "2026-04-01", "completed",  6, 1),
    (5, 2, 1,  "2026-04-02", "completed",  6, 1),
    (6, 3, 1,  "2026-04-03", "completed",  6, 1),
    (7, 1, 3,  "2026-04-01", "completed",  6, 1),
    (8, 2, 3,  "2026-04-02", "completed",  6, 1),
    (9, 3, 3,  "2026-04-03", "completed",  6, 1),
    (10, 1, 4, "2026-04-01", "completed",  6, 1),
    (11, 2, 4, "2026-04-02", "completed",  6, 1),
]

if __name__ == "__main__":
    print("Seeding medical lab data...")
    write_csv("users.txt", users)
    write_csv("patients.txt", patients)
    write_csv("lab_tests.txt", lab_tests)
    write_csv("test_results.txt", test_results)
    write_csv("requests.txt", requests)
    print(f"\nDone. All files in {DATA_DIR}/")
    print("Test login credentials:")
    print("  Patients:  alice / pass123   |  bob / pass123   |  charlie / pass123")
    print("  Techs:     tech1 / lab456    |  tech2 / lab456")
    print("  Admin:     admin1 / admin99")
