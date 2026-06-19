"""
Author: CitiDeveloper
Created: 2026-06-19

PatientManagementSystem — CLI application for managing patient records with CRUD operations.
"""

from patient import Patient
from database import PatientDatabase


class PatientManagementSystem:
    """
    CLI interface for patient management operations.
    """

    def __init__(self):
        """Initialize the patient management system."""
        self.db = PatientDatabase()

    def display_menu(self):
        """Display main menu options."""
        print("\n========== Patient Management System ==========")
        print("1. Add New Patient")
        print("2. View All Patients")
        print("3. View Patient Details")
        print("4. Update Patient")
        print("5. Delete Patient")
        print("6. Exit")
        print("==============================================")

    def add_patient(self):
        """Add a new patient to the system."""
        print("\n--- Add New Patient ---")
        try:
            name = input("Enter patient name: ").strip()
            age = int(input("Enter patient age: "))
            email = input("Enter patient email: ").strip()
            phone = input("Enter patient phone: ").strip()
            condition = input("Enter medical condition: ").strip()

            if not all([name, age, email, phone, condition]):
                print("Error: All fields are required.")
                return

            patient = Patient(name, age, email, phone, condition)
            patient_id = self.db.create_patient(patient)
            print(f"Patient added successfully with ID: {patient_id}")
        except ValueError:
            print("Error: Invalid input. Please enter correct data types.")

    def view_all_patients(self):
        """Display all patients in the system."""
        print("\n--- All Patients ---")
        patients = self.db.get_all_patients()

        if not patients:
            print("No patients found.")
            return

        for patient in patients:
            print(f"\nID: {patient.patient_id}")
            print(f"Name: {patient.name}")
            print(f"Age: {patient.age}")
            print(f"Email: {patient.email}")
            print(f"Phone: {patient.phone}")
            print(f"Condition: {patient.condition}")

    def view_patient_details(self):
        """View details of a specific patient."""
        print("\n--- View Patient Details ---")
        try:
            patient_id = int(input("Enter patient ID: "))
            patient = self.db.get_patient(patient_id)

            if patient:
                print(f"\nID: {patient.patient_id}")
                print(f"Name: {patient.name}")
                print(f"Age: {patient.age}")
                print(f"Email: {patient.email}")
                print(f"Phone: {patient.phone}")
                print(f"Condition: {patient.condition}")
            else:
                print(f"Patient with ID {patient_id} not found.")
        except ValueError:
            print("Error: Please enter a valid patient ID.")

    def update_patient(self):
        """Update an existing patient's information."""
        print("\n--- Update Patient ---")
        try:
            patient_id = int(input("Enter patient ID to update: "))
            patient = self.db.get_patient(patient_id)

            if not patient:
                print(f"Patient with ID {patient_id} not found.")
                return

            print("\nLeave blank to keep current value:")
            name = input(f"Name ({patient.name}): ").strip() or patient.name
            age_input = input(f"Age ({patient.age}): ").strip()
            age = int(age_input) if age_input else patient.age
            email = input(f"Email ({patient.email}): ").strip() or patient.email
            phone = input(f"Phone ({patient.phone}): ").strip() or patient.phone
            condition = (
                input(f"Condition ({patient.condition}): ").strip() or patient.condition
            )

            updated_patient = Patient(name, age, email, phone, condition)
            if self.db.update_patient(patient_id, updated_patient):
                print("Patient updated successfully.")
            else:
                print("Error updating patient.")
        except ValueError:
            print("Error: Invalid input.")

    def delete_patient(self):
        """Delete a patient from the system."""
        print("\n--- Delete Patient ---")
        try:
            patient_id = int(input("Enter patient ID to delete: "))
            patient = self.db.get_patient(patient_id)

            if not patient:
                print(f"Patient with ID {patient_id} not found.")
                return

            confirm = (
                input(f"Are you sure you want to delete {patient.name}? (yes/no): ")
                .strip()
                .lower()
            )
            if confirm == "yes":
                if self.db.delete_patient(patient_id):
                    print("Patient deleted successfully.")
                else:
                    print("Error deleting patient.")
            else:
                print("Deletion cancelled.")
        except ValueError:
            print("Error: Please enter a valid patient ID.")

    def run(self):
        """Run the main menu loop."""
        while True:
            self.display_menu()
            choice = input("Enter your choice (1-6): ").strip()

            if choice == "1":
                self.add_patient()
            elif choice == "2":
                self.view_all_patients()
            elif choice == "3":
                self.view_patient_details()
            elif choice == "4":
                self.update_patient()
            elif choice == "5":
                self.delete_patient()
            elif choice == "6":
                print("\nExiting Patient Management System. Goodbye!")
                self.db.close()
                break
            else:
                print("Invalid choice. Please enter a number between 1 and 6.")


if __name__ == "__main__":
    system = PatientManagementSystem()
    system.run()


"""
---- Summary ----
PatientManagementSystem: CLI application for managing patient records with CRUD operations.
Methods: display_menu(), add_patient(), view_all_patients(), view_patient_details(),
         update_patient(), delete_patient(), run()
"""
