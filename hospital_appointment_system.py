"""Core domain objects for a hospital appointment system."""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import datetime
from typing import List


@dataclass(frozen=True)
class PatientId:
    """A lightweight value object used to identify a patient."""

    value: str

    def __str__(self) -> str:
        return self.value


@dataclass
class Patient:
    name: str
    age: int
    patient_id: PatientId | str


class Appointment:
    """An appointment assigned to one patient at a particular time."""

    def __init__(
        self,
        duration_minutes: int,
        patient: Patient | None = None,
        time_slot: datetime | str | None = None,
    ) -> None:
        self.patient = patient
        self.time_slot = time_slot
        self.duration_minutes = duration_minutes

    @property
    def duration_minutes(self) -> int:
        return self._duration_minutes

    @duration_minutes.setter
    def duration_minutes(self, value: int) -> None:
        if not isinstance(value, int) or isinstance(value, bool) or not 10 <= value <= 120:
            raise ValueError("Appointment duration must be between 10 and 120 minutes.")
        self._duration_minutes = value


class NotificationChannel(ABC):
    @abstractmethod
    def send(self, message: str) -> None:
        """Send a notification message."""


class SMSNotifier(NotificationChannel):
    def send(self, message: str) -> None:
        print(f"SMS: {message}")


class EmailNotifier(NotificationChannel):
    def send(self, message: str) -> None:
        print(f"Email: {message}")


class MockNotifier(NotificationChannel):
    """Test double that records messages instead of delivering them."""

    def __init__(self) -> None:
        self.messages: List[str] = []
        self.sent_messages = self.messages

    def send(self, message: str) -> None:
        self.messages.append(message)


@dataclass
class Doctor:
    name: str
    specialty: str = "General"
    appointments: List[Appointment] = field(default_factory=list)

    def add_appointment(self, appointment: Appointment) -> None:
        if appointment.time_slot in {item.time_slot for item in self.appointments}:
            raise ValueError(f"{self.name} already has an appointment at this time.")
        self.appointments.append(appointment)

    def __getitem__(self, time_slot: datetime) -> Appointment:
        """Return this doctor's appointment at *time_slot*.

        Raises KeyError when no matching appointment exists.
        """
        for appointment in self.appointments:
            if appointment.time_slot == time_slot:
                return appointment
        raise KeyError(f"No appointment scheduled for {time_slot!r}.")


@dataclass
class Clinic:
    name: str
    doctors: List[Doctor] = field(default_factory=list)

    def add_doctor(self, doctor: Doctor) -> None:
        self.doctors.append(doctor)

    def __len__(self) -> int:
        """Return the total number of appointments across all doctors."""
        return sum(len(doctor.appointments) for doctor in self.doctors)


# Assignment wording sometimes uses this exact spelling.  Keep it as an
# alias while exposing the conventional Python class name above.
Patient_id = PatientId
