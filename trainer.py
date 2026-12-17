
"""
Trainer module.

Defines the Trainer class for gym trainer management.
"""


class Trainer:
    """Represent a gym trainer."""

    def __init__(self, trainer_id, name, specialization, phone):
        """Initialize a gym trainer."""
        self.trainer_id = trainer_id
        self.name = name
        self.specialization = specialization
        self.phone = phone

    def display_details(self):
        """Display trainer information."""
        print("\n--- Trainer Details ---")
        print(f"Trainer ID: {self.trainer_id}")
        print(f"Name: {self.name}")
        print(f"Specialization: {self.specialization}")
        print(f"Phone: {self.phone}")

    def update_specialization(self, specialization):
        """Update trainer specialization."""
        self.specialization = specialization
        print("Specialization updated successfully.")

    def update_phone(self, phone):
        """Update trainer phone number."""
        self.phone = phone
        print("Trainer phone updated successfully.")

    def get_trainer_id(self):
        """Return trainer ID."""
        return self.trainer_id

    def get_name(self):
        """Return trainer name."""
        return self.name
