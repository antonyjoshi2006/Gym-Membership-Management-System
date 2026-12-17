
"""
File Manager module.

Handles CSV file reading and writing operations.
"""

import csv
import os


class FileManager:
    """Manage CSV files used by the gym application."""

    def __init__(self, folder="data"):
        """Initialize the data folder."""
        self.folder = folder
        os.makedirs(self.folder, exist_ok=True)

    def get_path(self, filename):
        """Return the full path of a data file."""
        return os.path.join(self.folder, filename)

    def read_file(self, filename):
        """Read records from a CSV file."""
        path = self.get_path(filename)

        try:
            with open(path, "r", newline="", encoding="utf-8") as file:
                reader = csv.DictReader(file)
                return list(reader)

        except FileNotFoundError:
            print(f"File {filename} not found. Creating an empty file.")
            return []

        except PermissionError:
            print(f"Permission denied when reading {filename}.")
            return []

        except csv.Error as error:
            print(f"CSV reading error: {error}")
            return []

    def write_file(self, filename, fieldnames, records):
        """Write records into a CSV file."""
        path = self.get_path(filename)

        try:
            with open(path, "w", newline="", encoding="utf-8") as file:
                writer = csv.DictWriter(
                    file,
                    fieldnames=fieldnames
                )
                writer.writeheader()
                writer.writerows(records)

        except (OSError, csv.Error) as error:
            print(f"Error saving {filename}: {error}")

    def append_file(self, filename, fieldnames, record):
        """Append one record to a CSV file."""
        path = self.get_path(filename)
        file_exists = os.path.exists(path)

        try:
            with open(path, "a", newline="", encoding="utf-8") as file:
                writer = csv.DictWriter(
                    file,
                    fieldnames=fieldnames
                )

                if not file_exists or os.path.getsize(path) == 0:
                    writer.writeheader()

                writer.writerow(record)

        except (OSError, csv.Error) as error:
            print(f"Error adding record: {error}")

    def file_exists(self, filename):
        """Check whether a data file exists."""
        return os.path.exists(self.get_path(filename))
