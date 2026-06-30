"""
seed_demo_data.py — Populates the database with realistic dummy Nigerian
driver records (including QR codes) for demo/defense purposes.

Run AFTER setup.py:
    python seed_demo_data.py

Safe to run multiple times — skips a record if that license number already exists.
"""
import uuid
from datetime import date, timedelta

from db import query
from app import generate_qr_for_driver  # reuses the same QR generation logic as the live app

DEMO_DRIVERS = [
    {
        "full_name": "Adebayo Olamide Johnson",
        "phone_number": "08031234567",
        "address": "14 Allen Avenue, Ikeja, Lagos",
        "license_number": "LASDL-2021-004417",
        "license_class": "Class B",
        "license_expiry": date.today() + timedelta(days=400),   # Valid
        "plate_number": "LND-442-XA",
        "vehicle_make": "Toyota", "vehicle_model": "Camry", "vehicle_color": "Black",
        "chassis_number": "JTNBE46K903123456",
        "vehicle_expiry": date.today() + timedelta(days=200),   # Valid
        "rw_certificate_number": "RW-LG-009921",
        "rw_center": "Ojodu Vehicle Inspection Office",
        "rw_expiry": date.today() + timedelta(days=60),         # Valid
        "policy_number": "AIICO-MTR-77210",
        "provider_name": "AIICO Insurance",
        "policy_type": "Comprehensive",
        "insurance_expiry": date.today() + timedelta(days=120), # Valid
    },
    {
        "full_name": "Chioma Ngozi Eze",
        "phone_number": "08123456789",
        "address": "22 Aba Road, Port Harcourt, Rivers State",
        "license_number": "RVDL-2019-118822",
        "license_class": "Class C",
        "license_expiry": date.today() - timedelta(days=30),    # Expired
        "plate_number": "RIV-118-PK",
        "vehicle_make": "Honda", "vehicle_model": "Accord", "vehicle_color": "Silver",
        "chassis_number": "1HGCM82633A123789",
        "vehicle_expiry": date.today() + timedelta(days=90),
        "rw_certificate_number": "RW-RV-004471",
        "rw_center": "Port Harcourt VIO Office",
        "rw_expiry": date.today() - timedelta(days=10),         # Expired
        "policy_number": "LEADWAY-MTR-33910",
        "provider_name": "Leadway Assurance",
        "policy_type": "Third Party",
        "insurance_expiry": date.today() + timedelta(days=45),
    },
    {
        "full_name": "Ibrahim Musa Garba",
        "phone_number": "08056781234",
        "address": "5 Murtala Mohammed Way, Kano",
        "license_number": "KNDL-2022-205518",
        "license_class": "Class A",
        "license_expiry": date.today() + timedelta(days=730),
        "plate_number": "KN-205-AB",
        "vehicle_make": "Toyota", "vehicle_model": "Hilux", "vehicle_color": "White",
        "chassis_number": "MR0FZ29G701123987",
        "vehicle_expiry": date.today() + timedelta(days=15),
        "rw_certificate_number": "RW-KN-100231",
        "rw_center": "Kano VIO Office",
        "rw_expiry": date.today() + timedelta(days=300),
        "policy_number": "NEM-MTR-55102",
        "provider_name": "NEM Insurance",
        "policy_type": "Comprehensive",
        "insurance_expiry": date.today() - timedelta(days=5),   # Expired
    },
    {
        "full_name": "Funmilayo Adeyemi Okafor",
        "phone_number": "07098765432",
        "address": "10 Awolowo Road, Bodija, Ibadan",
        "license_number": "OYDL-2020-077651",
        "license_class": "Class B",
        "license_expiry": date.today() + timedelta(days=550),
        "plate_number": "OYO-077-FX",
        "vehicle_make": "Kia", "vehicle_model": "Rio", "vehicle_color": "Red",
        "chassis_number": "KNADC512BG6123654",
        "vehicle_expiry": date.today() + timedelta(days=180),
        "rw_certificate_number": "RW-OY-005512",
        "rw_center": "Bodija VIO Office",
        "rw_expiry": date.today() + timedelta(days=400),
        "policy_number": "AXAMANSARD-MTR-21345",
        "provider_name": "AXA Mansard Insurance",
        "policy_type": "Comprehensive",
        "insurance_expiry": date.today() + timedelta(days=220),
    },
    {
        "full_name": "Emeka Chukwuma Nwosu",
        "phone_number": "08167891234",
        "address": "33 New Market Road, Onitsha, Anambra",
        "license_number": "ANDL-2018-099012",
        "license_class": "Class D",
        "license_expiry": date.today() - timedelta(days=120),   # Expired
        "plate_number": "AN-099-CN",
        "vehicle_make": "Mercedes-Benz", "vehicle_model": "Sprinter", "vehicle_color": "Blue",
        "chassis_number": "WDB9066331R123478",
        "vehicle_expiry": date.today() - timedelta(days=20),    # Expired
        "rw_certificate_number": "RW-AN-007733",
        "rw_center": "Onitsha VIO Office",
        "rw_expiry": date.today() + timedelta(days=10),
        "policy_number": "CORNERSTONE-MTR-66781",
        "provider_name": "Cornerstone Insurance",
        "policy_type": "Third Party",
        "insurance_expiry": date.today() + timedelta(days=30),
    },
    {
        "full_name": "Hauwa Bello Sani",
        "phone_number": "08145678901",
        "address": "Plot 7 Ahmadu Bello Way, Kaduna",
        "license_number": "KDDL-2023-301187",
        "license_class": "Class B",
        "license_expiry": date.today() + timedelta(days=900),
        "plate_number": "KD-301-HB",
        "vehicle_make": "Hyundai", "vehicle_model": "Elantra", "vehicle_color": "Grey",
        "chassis_number": "KMHDH41CP8U123901",
        "vehicle_expiry": date.today() + timedelta(days=250),
        "rw_certificate_number": "RW-KD-002214",
        "rw_center": "Kaduna VIO Office",
        "rw_expiry": date.today() + timedelta(days=500),
        "policy_number": "SOVEREIGN-MTR-89012",
        "provider_name": "Sovereign Trust Insurance",
        "policy_type": "Comprehensive",
        "insurance_expiry": date.today() + timedelta(days=310),
    },
    {
        "full_name": "Tunde Adeyinka Bakare",
        "phone_number": "08109876543",
        "address": "18 Ring Road, Benin City, Edo State",
        "license_number": "EDDL-2017-455390",
        "license_class": "Class C",
        "license_expiry": date.today() + timedelta(days=60),
        "plate_number": "ED-455-TB",
        "vehicle_make": "Nissan", "vehicle_model": "Almera", "vehicle_color": "Green",
        "chassis_number": "SJNFAAN17U0123567",
        "vehicle_expiry": date.today() - timedelta(days=3),     # Expired
        "rw_certificate_number": "RW-ED-008845",
        "rw_center": "Benin City VIO Office",
        "rw_expiry": date.today() + timedelta(days=150),
        "policy_number": "CONSOLIDATED-MTR-44290",
        "provider_name": "Consolidated Hallmark Insurance",
        "policy_type": "Third Party",
        "insurance_expiry": date.today() + timedelta(days=75),
    },
    {
        "full_name": "Zainab Aliyu Mohammed",
        "phone_number": "08178903456",
        "address": "9 Yakubu Gowon Way, Jos, Plateau State",
        "license_number": "PLDL-2021-188430",
        "license_class": "Class B",
        "license_expiry": date.today() + timedelta(days=310),
        "plate_number": "PL-188-ZA",
        "vehicle_make": "Toyota", "vehicle_model": "Corolla", "vehicle_color": "Wine Red",
        "chassis_number": "JT2BF22K9X0123890",
        "vehicle_expiry": date.today() + timedelta(days=140),
        "rw_certificate_number": "RW-PL-003367",
        "rw_center": "Jos VIO Office",
        "rw_expiry": date.today() + timedelta(days=270),
        "policy_number": "MUTUAL-MTR-90871",
        "provider_name": "Mutual Benefits Assurance",
        "policy_type": "Comprehensive",
        "insurance_expiry": date.today() + timedelta(days=190),
    },
]


def seed():
    admin = query("SELECT id FROM officers ORDER BY id LIMIT 1", fetchone=True)
    if not admin:
        print("No officer account found — run setup.py first.")
        return
    officer_id = admin["id"]

    inserted = 0
    for d in DEMO_DRIVERS:
        existing = query(
            "SELECT id FROM driver_license WHERE license_number = %s",
            (d["license_number"],), fetchone=True,
        )
        if existing:
            print(f"  skip (already exists): {d['full_name']}")
            continue

        reference_id = str(uuid.uuid4())
        driver_id = query(
            "INSERT INTO drivers (reference_id, full_name, phone_number, address, registered_by) "
            "VALUES (%s, %s, %s, %s, %s)",
            (reference_id, d["full_name"], d["phone_number"], d["address"], officer_id),
            commit=True,
        )

        query(
            "INSERT INTO driver_license (driver_id, license_number, license_class, date_issued, date_expiry) "
            "VALUES (%s, %s, %s, %s, %s)",
            (driver_id, d["license_number"], d["license_class"],
             date.today() - timedelta(days=400), d["license_expiry"]),
            commit=True,
        )

        query(
            "INSERT INTO vehicle_particulars "
            "(driver_id, plate_number, vehicle_make, vehicle_model, vehicle_color, chassis_number, date_issued, date_expiry) "
            "VALUES (%s, %s, %s, %s, %s, %s, %s, %s)",
            (driver_id, d["plate_number"], d["vehicle_make"], d["vehicle_model"], d["vehicle_color"],
             d["chassis_number"], date.today() - timedelta(days=300), d["vehicle_expiry"]),
            commit=True,
        )

        query(
            "INSERT INTO road_worthiness (driver_id, certificate_number, date_issued, date_expiry, inspection_center) "
            "VALUES (%s, %s, %s, %s, %s)",
            (driver_id, d["rw_certificate_number"], date.today() - timedelta(days=200),
             d["rw_expiry"], d["rw_center"]),
            commit=True,
        )

        query(
            "INSERT INTO insurance (driver_id, policy_number, provider_name, policy_type, date_issued, date_expiry) "
            "VALUES (%s, %s, %s, %s, %s, %s)",
            (driver_id, d["policy_number"], d["provider_name"], d["policy_type"],
             date.today() - timedelta(days=180), d["insurance_expiry"]),
            commit=True,
        )

        qr_path, verify_url = generate_qr_for_driver(reference_id)
        query("UPDATE drivers SET photo_path = %s WHERE id = %s", (qr_path, driver_id), commit=True)

        print(f"  added: {d['full_name']}  ({verify_url})")
        inserted += 1

    print(f"\nDone. {inserted} demo driver(s) added.")


if __name__ == "__main__":
    seed()
