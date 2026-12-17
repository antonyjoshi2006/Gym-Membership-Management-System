
"""
Gym module.

Contains the Gym class, which manages gym operations.
"""

from datetime import date

from member import Member
from membership import Membership
from trainer import Trainer
from file_manager import FileManager


class Gym:
    """Manage the operations of a gym."""

    def __init__(self):
        """Initialize the gym and load existing records."""
        self.manager = FileManager()

        self.members = []
        self.memberships = []
        self.trainers = []
        self.attendance = []

        self.load_data()

    def load_data(self):
        """Load all saved records from CSV files."""

        for row in self.manager.read_file("members.csv"):
            member = Member(
                row["member_id"],
                row["name"],
                int(row["age"]),
                row["phone"],
                row["email"]
            )
            self.members.append(member)

        for row in self.manager.read_file("memberships.csv"):
            membership = Membership(
                row["membership_id"],
                row["member_id"],
                row["plan"].strip().title()
            )
            membership.status = row["status"].strip().title()
            self.memberships.append(membership)

        for row in self.manager.read_file("trainers.csv"):
            trainer = Trainer(
                row["trainer_id"],
                row["name"],
                row["specialization"],
                row["phone"]
            )
            self.trainers.append(trainer)

        self.attendance = self.manager.read_file("attendance.csv")

    def save_members(self):
        """Save member records."""
        records = [
            {
                "member_id": m.member_id,
                "name": m.name,
                "age": m.age,
                "phone": m.phone,
                "email": m.email
            }
            for m in self.members
        ]

        self.manager.write_file(
            "members.csv",
            ["member_id", "name", "age", "phone", "email"],
            records
        )

    def save_memberships(self):
        """Save membership records."""
        records = [
            {
                "membership_id": m.membership_id,
                "member_id": m.member_id,
                "plan": m.plan,
                "status": m.status
            }
            for m in self.memberships
        ]

        self.manager.write_file(
            "memberships.csv",
            ["membership_id", "member_id", "plan", "status"],
            records
        )

    def save_trainers(self):
        """Save trainer records."""
        records = [
            {
                "trainer_id": t.trainer_id,
                "name": t.name,
                "specialization": t.specialization,
                "phone": t.phone
            }
            for t in self.trainers
        ]

        self.manager.write_file(
            "trainers.csv",
            ["trainer_id", "name", "specialization", "phone"],
            records
        )

    def save_attendance(self):
        """Save attendance records."""
        self.manager.write_file(
            "attendance.csv",
            ["member_id", "date"],
            self.attendance
        )

    def add_member(self, member):
        """Register a new gym member."""
        if any(m.member_id == member.member_id for m in self.members):
            raise ValueError("Member ID already exists.")

        if member.age <= 0:
            raise ValueError("Age must be greater than zero.")

        self.members.append(member)
        self.save_members()

        print("Member registered successfully.")

    def view_members(self):
        """Display all registered members."""
        if not self.members:
            print("No members registered.")
            return

        for member in self.members:
            member.display_details()

    def search_member(self, member_id):
        """Search for a member using their ID."""
        for member in self.members:
            if member.member_id == member_id:
                member.display_details()
                return member

        print("Member not found.")
        return None

    def remove_member(self, member_id):
        """Remove a member and related records."""
        member = self.search_member(member_id)

        if member is None:
            return

        self.members.remove(member)

        # Remove associated memberships and attendance.
        self.memberships = [
            m for m in self.memberships
            if m.member_id != member_id
        ]

        self.attendance = [
            a for a in self.attendance
            if a["member_id"] != member_id
        ]

        self.save_members()
        self.save_memberships()
        self.save_attendance()

        print("Member removed successfully.")

    def assign_membership(self, member_id, plan):
        """Assign a membership plan to a member."""
        if not any(m.member_id == member_id for m in self.members):
            print("Member does not exist.")
            return

        plan = plan.strip().title()

        if plan not in Membership.PLANS:
            print("Invalid membership plan.")
            return

        if any(
            m.member_id == member_id
            and m.status.strip().title() == "Active"
            for m in self.memberships
        ):
            print("Member already has an active membership.")
            return

        cancelled_membership = next(
            (
                m for m in reversed(self.memberships)
                if m.member_id == member_id
                and m.status.strip().title() == "Cancelled"
            ),
            None
        )

        if cancelled_membership is not None:
            cancelled_membership.renew_membership(plan)
            self.save_memberships()

            print("Membership assigned successfully.")
            cancelled_membership.display_membership()
            return

        existing_numbers = []
        for membership in self.memberships:
            if membership.membership_id.startswith("MS"):
                suffix = membership.membership_id[2:]
                if suffix.isdigit():
                    existing_numbers.append(int(suffix))

        next_number = max(existing_numbers, default=0) + 1
        membership_id = f"MS{next_number:03d}"

        membership = Membership(
            membership_id,
            member_id,
            plan
        )

        self.memberships.append(membership)
        self.save_memberships()

        print("Membership assigned successfully.")
        membership.display_membership()

    def view_memberships(self):
        """Display all membership records."""
        if not self.memberships:
            print("No membership records found.")
            return

        for membership in self.memberships:
            membership.display_membership()

    def add_trainer(self, trainer):
        """Register a new trainer."""
        if any(
            t.trainer_id == trainer.trainer_id
            for t in self.trainers
        ):
            raise ValueError("Trainer ID already exists.")

        self.trainers.append(trainer)
        self.save_trainers()

        print("Trainer registered successfully.")

    def view_trainers(self):
        """Display all registered trainers."""
        if not self.trainers:
            print("No trainers registered.")
            return

        for trainer in self.trainers:
            trainer.display_details()

    def record_attendance(self, member_id):
        """Record a member's attendance."""
        member = self.search_member(member_id)

        if member is None:
            return

        active_memberships = [
            m for m in self.memberships
            if m.member_id == member_id
            and m.status == "Active"
        ]

        if not active_memberships:
            print("Member does not have an active membership.")
            return

        today = str(date.today())

        already_recorded = any(
            a["member_id"] == member_id
            and a["date"] == today
            for a in self.attendance
        )

        if already_recorded:
            print("Attendance already recorded today.")
            return

        self.attendance.append({
            "member_id": member_id,
            "date": today
        })

        self.save_attendance()

        print("Attendance recorded successfully.")

    def view_attendance(self):
        """Display all attendance records."""
        if not self.attendance:
            print("No attendance records found.")
            return

        print("\n--- Attendance Records ---")

        for record in self.attendance:
            print(
                f"Member ID: {record['member_id']} | "
                f"Date: {record['date']}"
            )

    def generate_report(self):
        """Generate a summary of gym information."""
        active_memberships = sum(
            1 for m in self.memberships
            if m.status == "Active"
        )

        cancelled_memberships = sum(
            1 for m in self.memberships
            if m.status == "Cancelled"
        )

        print("\n========== GYM REPORT ==========")
        print(f"Total Members: {len(self.members)}")
        print(f"Total Trainers: {len(self.trainers)}")
        print(f"Total Memberships: {len(self.memberships)}")
        print(f"Active Memberships: {active_memberships}")
        print(f"Cancelled Memberships: {cancelled_memberships}")
        print(f"Total Attendance Records: {len(self.attendance)}")

        total_revenue = sum(
            m.price for m in self.memberships
            if m.status == "Active"
        )

        print(f"Membership Revenue: ${total_revenue}")
        print("================================")
