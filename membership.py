
"""
Membership module.

Defines membership plans and their details.
"""


class Membership:
    """Represent a gym membership plan."""

    PLANS = {
        "Basic": {"duration": 30, "price": 30},
        "Standard": {"duration": 90, "price": 80},
        "Premium": {"duration": 180, "price": 140},
        "Annual": {"duration": 365, "price": 250}
    }

    def __init__(self, membership_id, member_id, plan):
        """Initialize a membership."""
        self.membership_id = membership_id
        self.member_id = member_id
        self.plan = plan

        details = self.PLANS[plan]
        self.duration = details["duration"]
        self.price = details["price"]
        self.status = "Active"

    def display_membership(self):
        """Display membership information."""
        print("\n--- Membership Details ---")
        print(f"Membership ID: {self.membership_id}")
        print(f"Member ID: {self.member_id}")
        print(f"Plan: {self.plan}")
        print(f"Duration: {self.duration} days")
        print(f"Price: ${self.price}")
        print(f"Status: {self.status}")

    def renew_membership(self, new_plan):
        """Renew membership with a selected plan."""
        if new_plan not in self.PLANS:
            raise ValueError("Invalid membership plan.")

        self.plan = new_plan
        self.duration = self.PLANS[new_plan]["duration"]
        self.price = self.PLANS[new_plan]["price"]
        self.status = "Active"

    def cancel_membership(self):
        """Cancel the membership."""
        self.status = "Cancelled"

    def get_price(self):
        """Return the membership price."""
        return self.price

    def get_status(self):
        """Return membership status."""
        return self.status
