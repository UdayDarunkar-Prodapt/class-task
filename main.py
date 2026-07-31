"""Run a short Hospital Appointment System demonstration."""

from hospital_appointment_system import (
    Appointment,
    Clinic,
    Doctor,
    EmailNotifier,
    Patient,
)


def main() -> None:
    patient = Patient("Asha Sharma", 30, "P-001")
    doctor = Doctor("Dr. Rao", "Cardiology")

    appointment = Appointment(30, patient, "10:00 AM")
    doctor.add_appointment(appointment)

    clinic = Clinic("City Clinic")
    clinic.add_doctor(doctor)

    print(f"Clinic: {clinic.name}")
    print(f"Total appointments: {len(clinic)}")
    print(f"Appointment at 10:00 AM: {doctor['10:00 AM'].patient.name}")

    EmailNotifier().send("Your appointment with Dr. Rao is at 10:00 AM.")


if __name__ == "__main__":
    main()
