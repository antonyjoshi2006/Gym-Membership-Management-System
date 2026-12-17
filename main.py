
"""
Gym Membership Management System.

This module provides the interactive menu and handles
user input for the gym management application.
"""

from gym import Gym
from member import Member
from trainer import Trainer
from membership import Membership


def display_menu():
    """Display the main application menu."""
    print("\n======================================")
    print("   GYM MEMBERSHIP MANAGEMENT SYSTEM")
    print("======================================")
    print("1. Register New Member")
    print("2. View All Members")
    print("3. Search Member")
    print("4. Remove Member")
    print("5. Assign Membership")
    print("6. View Memberships")
    print("7. Register New Trainer")
    print("8. View Trainers")
    print("9. Record Attendance")
    print("10. View Attendance")
    print("11. Generate Gym Report")
    print("12. Cancel Membership")
    print("0. Exit")
    print("======================================")


def register_member(gym):
    """Collect member information and register a member."""
    try:
        member_id = input("Enter Member ID: ").strip().upper()
        name = input("Enter Full Name: ").strip()
        age = int(input("Enter Age: "))
        phone = input("Enter Phone Number: ").strip()
        email = input("Enter Email Address: ").strip()

        if not all([member_id, name, phone, email]):
            raise ValueError("All fields must be completed.")

        if age <= 0 or age > 120:
            raise ValueError("Please enter a valid age.")

        if "@" not in email:
            raise ValueError("Please enter a valid email address.")

        member = Member(member_id, name, age, phone, email)

        gym.add_member(member)

    except ValueError as error:
        print(f"Input Error: {error}")


def register_trainer(gym):
    """Collect trainer information and register a trainer."""
    try:
        trainer_id = input("Enter Trainer ID: ").strip().upper()
        name = input("Enter Trainer Name: ").strip()
        specialization = input("Enter Specialization: ").strip()
        phone = input("Enter Phone Number: ").strip()

        if not all([trainer_id, name, specialization, phone]):
            raise ValueError("All fields must be completed.")

        trainer = Trainer(
            trainer_id,
            name,
            specialization,
            phone
        )

        gym.add_trainer(trainer)

    except ValueError as error:
        print(f"Input Error: {error}")


def assign_membership(gym):
    """Assign a membership plan to an existing member."""
    print("\n--- Available Membership Plans ---")

    for plan, details in Membership.PLANS.items():
        print(
            f"{plan} - {details['duration']} days "
            f"- ${details['price']}"
        )

    member_id = input("Enter Member ID: ").strip().upper()
    plan = input("Enter Membership Plan: ").strip().title()

    # Check whether the member exists.
    if not any(m.member_id == member_id for m in gym.members):
        print("Member does not exist.")
        return

    # Check whether the selected plan is valid.
    if plan not in Membership.PLANS:
        print("Invalid membership plan.")
        return

    # Prevent duplicate active memberships.
    for membership in gym.memberships:
        if (
            membership.member_id == member_id
            and membership.status == "Active"
        ):
            print("This member already has an active membership.")
            print("Cancel the existing membership before assigning a new one.")
            return

    # Assign the selected membership.
    gym.assign_membership(member_id, plan)


def cancel_membership(gym):
    """Cancel an existing active membership."""
    member_id = input("Enter Member ID: ").strip().upper()

    matching_memberships = [
        membership
        for membership in gym.memberships
        if membership.member_id == member_id
        and membership.status == "Active"
    ]

    if not matching_memberships:
        print("No active membership found for this member.")
        return

    for membership in matching_memberships:
        membership.cancel_membership()

    gym.save_memberships()

    print("Membership cancelled successfully.")


def run_application():
    """Run the interactive gym management application."""
    gym = Gym()

    print("\nWelcome to the Gym Membership Management System!")

    while True:
        display_menu()

        choice = input("Enter your choice: ").strip()

        try:
            if choice == "1":
                register_member(gym)

            elif choice == "2":
                gym.view_members()

            elif choice == "3":
                member_id = input(
                    "Enter Member ID: "
                ).strip().upper()

                gym.search_member(member_id)

            elif choice == "4":
                member_id = input(
                    "Enter Member ID: "
                ).strip().upper()

                gym.remove_member(member_id)

            elif choice == "5":
                assign_membership(gym)

            elif choice == "6":
                gym.view_memberships()

            elif choice == "7":
                register_trainer(gym)

            elif choice == "8":
                gym.view_trainers()

            elif choice == "9":
                member_id = input(
                    "Enter Member ID: "
                ).strip().upper()

                gym.record_attendance(member_id)

            elif choice == "10":
                gym.view_attendance()

            elif choice == "11":
                gym.generate_report()

            elif choice == "12":
                cancel_membership(gym)

            elif choice == "0":
                print("\nThank you for using the Gym Management System!")
                print("Goodbye!")
                break

            else:
                print("Invalid choice. Please select a valid option.")

        except (ValueError, OSError, KeyError) as error:
            print(f"Operation Error: {error}")


if __name__ == "__main__":
    try:
        run_application()

    except KeyboardInterrupt:
        print("\nApplication interrupted. Goodbye!")

    except (OSError, ValueError, KeyError) as error:
        print(f"Application Error: {error}")
