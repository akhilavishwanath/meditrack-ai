import sqlite3
from datetime import datetime
from pathlib import Path

DB_NAME = "data/hospital_data.db"


# -----------------------------
# CONNECTION
# -----------------------------
def connect_db():
    Path(DB_NAME).parent.mkdir(parents=True, exist_ok=True)
    return sqlite3.connect(DB_NAME)


# -----------------------------
# CREATE TABLES
# -----------------------------
def create_database():
    conn = connect_db()
    cursor = conn.cursor()

    # Hospitals table (FINAL STRUCTURE)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Hospitals (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        district TEXT,
        latitude REAL,
        longitude REAL
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Medicines (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        medicine_name TEXT NOT NULL,
        category TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS MedicineReports (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        hospital_id INTEGER,
        medicine_id INTEGER,
        stock_quantity INTEGER,
        status TEXT,
        last_updated TEXT,
        FOREIGN KEY(hospital_id) REFERENCES Hospitals(id),
        FOREIGN KEY(medicine_id) REFERENCES Medicines(id)
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS GovernmentSchemes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        scheme_name TEXT NOT NULL,
        budget_allocated REAL,
        state_share REAL,
        central_share REAL,
        year INTEGER
    )
    """)

    conn.commit()
    conn.close()

    return None


def initialize_database():
    create_database()

    if fetch_hospitals():
        return

    hospitals = [
        ("Osmania General Hospital", "Hyderabad", 17.3850, 78.4867),
        ("Gandhi Hospital", "Hyderabad", 17.4126, 78.5089),
        ("MGM Hospital", "Warangal", 17.9784, 79.5941),
    ]
    medicines = [
        ("Paracetamol", "Fever"),
        ("Insulin", "Diabetes"),
        ("Amoxicillin", "Antibiotic"),
        ("Cetirizine", "Allergy"),
    ]
    schemes = [
        ("PM-JAY", 940600000000, 564360000000, 376240000000, 2025),
        ("NHM", 372270000000, 223362000000, 148908000000, 2025),
        ("Aarogyasri", 50000000000, 30000000000, 20000000000, 2025),
    ]

    for hospital in hospitals:
        insert_hospital(*hospital)

    for medicine in medicines:
        insert_medicine(*medicine)

    for scheme in schemes:
        insert_scheme(*scheme)

    seeded_reports = [
        build_report_tuple(1, 1, 45),
        build_report_tuple(1, 2, 0),
        build_report_tuple(2, 1, 12),
        build_report_tuple(2, 3, 70),
        build_report_tuple(3, 4, 160),
    ]
    insert_reports_bulk(seeded_reports)


# -----------------------------
# INSERT HOSPITAL
# -----------------------------
def insert_hospital(name, district, latitude, longitude):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        """
    INSERT INTO Hospitals(name, district, latitude, longitude)
    VALUES (?, ?, ?, ?)
    """,
        (name, district, latitude, longitude),
    )

    conn.commit()
    conn.close()


# -----------------------------
# INSERT MEDICINE
# -----------------------------
def insert_medicine(medicine_name, category):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        """
    INSERT INTO Medicines(medicine_name, category)
    VALUES (?, ?)
    """,
        (medicine_name, category),
    )

    conn.commit()
    conn.close()


# -----------------------------
# STATUS HELPER
# -----------------------------
def get_status(stock_quantity):
    if stock_quantity == 0:
        return "Out of Stock"
    elif stock_quantity < 20:
        return "Low Stock"
    else:
        return "Available"


# -----------------------------
# INSERT SINGLE REPORT
# -----------------------------
def insert_report_single(hospital_id, medicine_id, stock_quantity):
    conn = connect_db()
    cursor = conn.cursor()

    status = get_status(stock_quantity)
    last_updated = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cursor.execute(
        """
    INSERT INTO MedicineReports(
        hospital_id,
        medicine_id,
        stock_quantity,
        status,
        last_updated
    )
    VALUES (?, ?, ?, ?, ?)
    """,
        (hospital_id, medicine_id, stock_quantity, status, last_updated),
    )

    conn.commit()
    conn.close()


# -----------------------------
# BULK INSERT REPORTS
# -----------------------------
def insert_reports_bulk(reports):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.executemany(
        """
    INSERT INTO MedicineReports(
        hospital_id,
        medicine_id,
        stock_quantity,
        status,
        last_updated
    )
    VALUES (?, ?, ?, ?, ?)
    """,
        reports,
    )

    conn.commit()
    conn.close()


# -----------------------------
# BUILD REPORT TUPLE
# -----------------------------
def build_report_tuple(hospital_id, medicine_id, stock_quantity):
    status = get_status(stock_quantity)
    last_updated = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    return (hospital_id, medicine_id, stock_quantity, status, last_updated)


# -----------------------------
# FETCH HOSPITALS
# -----------------------------
def fetch_hospitals():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM Hospitals")
    data = cursor.fetchall()

    conn.close()
    return data


# -----------------------------
# FETCH MEDICINES
# -----------------------------
def fetch_medicines():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM Medicines")
    data = cursor.fetchall()

    conn.close()
    return data


# -----------------------------
# FETCH REPORTS
# -----------------------------
def fetch_reports():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        Hospitals.name,
        Medicines.medicine_name,
        MedicineReports.stock_quantity,
        MedicineReports.status,
        MedicineReports.last_updated
    FROM MedicineReports
    JOIN Hospitals ON Hospitals.id = MedicineReports.hospital_id
    JOIN Medicines ON Medicines.id = MedicineReports.medicine_id
    """)

    data = cursor.fetchall()
    conn.close()
    return data


# -----------------------------
# SEARCH MEDICINE
# -----------------------------
def search_medicine(name):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        """
    SELECT
        Hospitals.name,
        Medicines.medicine_name,
        MedicineReports.stock_quantity,
        MedicineReports.status
    FROM MedicineReports
    JOIN Hospitals ON Hospitals.id = MedicineReports.hospital_id
    JOIN Medicines ON Medicines.id = MedicineReports.medicine_id
    WHERE Medicines.medicine_name LIKE ?
    """,
        ("%" + name + "%",),
    )

    data = cursor.fetchall()
    conn.close()
    return data


# -----------------------------
# GOVERNMENT SCHEMES
# -----------------------------
def insert_scheme(scheme_name, budget_allocated, state_share, central_share, year):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        """
    INSERT INTO GovernmentSchemes(
        scheme_name,
        budget_allocated,
        state_share,
        central_share,
        year
    )
    VALUES (?, ?, ?, ?, ?)
    """,
        (scheme_name, budget_allocated, state_share, central_share, year),
    )

    conn.commit()
    conn.close()


def fetch_schemes():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM GovernmentSchemes")
    data = cursor.fetchall()

    conn.close()
    return data
