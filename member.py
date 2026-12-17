
"""
Member module.

Defines the Member class for managing gym members.
"""


class Member:
    """Represent a gym member."""

    def __init__(self, member_id, name, age, phone, email):
        """Initialize a new gym member."""
        self.member_id = member_id
        self.name = name
        self.age = age
        self.phone = phone
        self.email = email

    def display_details(self):
        """Display member information."""
        print("\n--- Member Details ---")
        print(f"Member ID: {self.member_id}")
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Phone: {self.phone}")
        print(f"Email: {self.email}")

    def update_phone(self, new_phone):
        """Update the member's phone number."""
        self.phone = new_phone
        print("Phone number updated successfully.")

    def update_email(self, new_email):
        """Update the member's email address."""
        self.email = new_email
        print("Email updated successfully.")

    def get_member_id(self):
        """Return the member ID."""
        return self.member_id

    def get_name(self):
        """Return the member's name."""
        return self.name
