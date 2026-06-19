"""
Author: CitiDeveloper
Created: 2026-06-19

PatientDatabase — manages patient data persistence using SQLite.
"""

import sqlite3
from patient import Patient


class PatientDatabase:
    """
    Manages patient database operations (CRUD).
    """

    def __init__(self, db_path="patients.db"):
        """
        Initialize database connection.
        @param db_path: path to SQLite database file
        """
        self.db_path = db_path
        self.connection = None
        self.initialize_database()

    def initialize_database(self):
        """Create database and tables if they don't exist."""
        self.connection = sqlite3.connect(self.db_path)
        self.connection.row_factory = sqlite3.Row
        cursor = self.connection.cursor()

        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS patients (
                patient_id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                age INTEGER NOT NULL,
                email TEXT NOT NULL,
                phone TEXT NOT NULL,
                condition TEXT NOT NULL
            )
        """
        )
        self.connection.commit()

    def create_patient(self, patient):
        """
        Create a new patient record.
        @param patient: Patient object
        @return: the newly created patient's id
        """
        cursor = self.connection.cursor()
        cursor.execute(
            """
            INSERT INTO patients (name, age, email, phone, condition)
            VALUES (?, ?, ?, ?, ?)
        """,
            (patient.name, patient.age, patient.email, patient.phone, patient.condition),
        )
        self.connection.commit()
        return cursor.lastrowid

    def get_patient(self, patient_id):
        """
        Retrieve a patient by id.
        @param patient_id: the patient's id
        @return: Patient object or None if not found
        """
        cursor = self.connection.cursor()
        cursor.execute("SELECT * FROM patients WHERE patient_id = ?", (patient_id,))
        row = cursor.fetchone()

        if row:
            return Patient(
                name=row["name"],
                age=row["age"],
                email=row["email"],
                phone=row["phone"],
                condition=row["condition"],
                patient_id=row["patient_id"],
            )
        return None

    def get_all_patients(self):
        """
        Retrieve all patients.
        @return: list of Patient objects
        """
        cursor = self.connection.cursor()
        cursor.execute("SELECT * FROM patients")
        rows = cursor.fetchall()

        patients = []
        for row in rows:
            patient = Patient(
                name=row["name"],
                age=row["age"],
                email=row["email"],
                phone=row["phone"],
                condition=row["condition"],
                patient_id=row["patient_id"],
            )
            patients.append(patient)
        return patients

    def update_patient(self, patient_id, patient):
        """
        Update an existing patient record.
        @param patient_id: the patient's id
        @param patient: Patient object with updated information
        @return: True if successful, False if patient not found
        """
        if not self.get_patient(patient_id):
            return False

        cursor = self.connection.cursor()
        cursor.execute(
            """
            UPDATE patients
            SET name = ?, age = ?, email = ?, phone = ?, condition = ?
            WHERE patient_id = ?
        """,
            (
                patient.name,
                patient.age,
                patient.email,
                patient.phone,
                patient.condition,
                patient_id,
            ),
        )
        self.connection.commit()
        return True

    def delete_patient(self, patient_id):
        """
        Delete a patient record.
        @param patient_id: the patient's id
        @return: True if successful, False if patient not found
        """
        if not self.get_patient(patient_id):
            return False

        cursor = self.connection.cursor()
        cursor.execute("DELETE FROM patients WHERE patient_id = ?", (patient_id,))
        self.connection.commit()
        return True

    def close(self):
        """Close database connection."""
        if self.connection:
            self.connection.close()


"""
---- Summary ----
PatientDatabase: manages patient data persistence using SQLite.
Methods: initialize_database(), create_patient(patient), get_patient(patient_id),
         get_all_patients(), update_patient(patient_id, patient), delete_patient(patient_id),
         close()
"""
