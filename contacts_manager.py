"""
===============================================================================
CONTACT MANAGEMENT SYSTEM
===============================================================================
A professional, menu-driven Contact Management System built with Python.
This application allows users to perform CRUD operations on contacts,
persist data using JSON, export contacts to CSV, and view statistics.

Author  : Sagar
Version : 1.0.0
Python  : 3.x
===============================================================================
"""

# =============================================================================
# Imports
# =============================================================================
import json
import csv
import re
import os
from datetime import datetime
from typing import Dict, Optional, List, Tuple, Any


# =============================================================================
# Constants
# =============================================================================
DATA_FILE = "contacts_data.json"
CSV_FILE = "contacts_export.csv"
DATE_FORMAT = "%Y-%m-%d %H:%M:%S"

VALID_GROUPS = ["Friends", "Family", "Work", "Other"]

# Menu options as constants for maintainability
MENU_OPTIONS = {
    1: "Add New Contact",
    2: "Search Contact",
    3: "Update Contact",
    4: "Delete Contact",
    5: "Display All Contacts",
    6: "Export Contacts to CSV",
    7: "Contact Statistics",
    8: "Exit",
}


# =============================================================================
# Helper Functions
# =============================================================================

def clear_screen() -> None:
    """
    Clear the terminal screen for better UX.
    Works on both Windows and Unix-based systems.
    """
    os.system("cls" if os.name == "nt" else "clear")


def print_header(title: str) -> None:
    """
    Print a formatted header with a title.

    Args:
        title: The title string to display in the header.
    """
    print("\n" + "=" * 50)
    print(f"{' ' * 5}{title.upper()}")
    print("=" * 50 + "\n")


def print_divider(char: str = "-", length: int = 50) -> None:
    """
    Print a visual divider line.

    Args:
        char: The character to use for the divider.
        length: Total length of the divider line.
    """
    print(char * length)


def get_current_timestamp() -> str:
    """
    Get the current date and time as a formatted string.

    Returns:
        Formatted timestamp string (YYYY-MM-DD HH:MM:SS).
    """
    return datetime.now().strftime(DATE_FORMAT)


# =============================================================================
# JSON Data Persistence Functions
# =============================================================================

def load_contacts() -> Dict[str, Dict[str, Any]]:
    """
    Load contacts from the JSON data file.

    If the file does not exist or is corrupted, an empty dictionary
    is returned to ensure the application continues without crashing.

    Returns:
        A dictionary of contacts loaded from the JSON file.
    """
    try:
        if not os.path.exists(DATA_FILE):
            # Create the file with an empty dictionary
            save_contacts({})
            return {}

        with open(DATA_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)
            # Ensure we always return a dictionary
            if not isinstance(data, dict):
                return {}
            return data

    except (json.JSONDecodeError, IOError) as error:
        print(f"[ERROR] Failed to load contacts: {error}")
        return {}


def save_contacts(contacts: Dict[str, Dict[str, Any]]) -> None:
    """
    Save contacts to the JSON data file.

    Writes the entire contacts dictionary to the JSON file with
    pretty-printing for readability.

    Args:
        contacts: The dictionary of contacts to save.
    """
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as file:
            json.dump(contacts, file, indent=4, ensure_ascii=False)
    except (IOError, TypeError) as error:
        print(f"[ERROR] Failed to save contacts: {error}")


# =============================================================================
# Validation Functions
# =============================================================================

def validate_phone(phone: str) -> Optional[str]:
    """
    Validate and clean a phone number.

    Removes spaces, dashes, brackets, and other non-digit characters.
    A valid phone number must contain between 10 and 15 digits.

    Args:
        phone: The raw phone number string to validate.

    Returns:
        Cleaned phone number (digits only) if valid, None otherwise.
    """
    if not phone or not phone.strip():
        print("[ERROR] Phone number cannot be empty.")
        return None

    # Remove all non-digit characters for validation
    cleaned = re.sub(r"[^\d]", "", phone)

    if len(cleaned) < 10 or len(cleaned) > 15:
        print("[ERROR] Phone number must contain 10 to 15 digits.")
        return None

    return cleaned


def validate_email(email: str) -> Optional[str]:
    """
    Validate an email address using a regular expression.

    Accepts blank email (Optional field).
    Rejects invalid email formats.

    Args:
        email: The email address string to validate.

    Returns:
        The validated email string if valid, None otherwise.
    """
    if not email or not email.strip():
        # Email is optional — return empty string if blank
        return ""

    email = email.strip().lower()

    # Standard email validation regex pattern
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"

    if not re.match(pattern, email):
        print("[ERROR] Invalid email format. Example: user@example.com")
        return None

    return email


def validate_name(name: str) -> Optional[str]:
    """
    Validate a contact name.

    A valid name cannot be empty and should have at least 2 characters.

    Args:
        name: The name string to validate.

    Returns:
        The stripped and title-cased name if valid, None otherwise.
    """
    if not name or not name.strip():
        print("[ERROR] Name cannot be empty.")
        return None

    cleaned = name.strip().title()

    if len(cleaned) < 2:
        print("[ERROR] Name must be at least 2 characters long.")
        return None

    return cleaned


def validate_group(group: str) -> Optional[str]:
    """
    Validate and assign a contact group.

    If the user enters nothing, defaults to "Other".
    Otherwise, the group must be one of the valid options.

    Args:
        group: The group name string to validate.

    Returns:
        A valid group name (capitalized), or None if invalid.
    """
    if not group or not group.strip():
        return "Other"

    # Capitalize first letter for consistency
    group = group.strip().capitalize()

    # Map common variations to standard groups
    group_mapping = {
        "Friend": "Friends",
        "Fam": "Family",
        "Fmly": "Family",
        "Wrk": "Work",
    }

    if group in group_mapping:
        group = group_mapping[group]

    if group not in VALID_GROUPS:
        print(f"[ERROR] Invalid group. Valid options: {', '.join(VALID_GROUPS)}")
        return None

    return group


# =============================================================================
# CRUD Operations
# =============================================================================

def add_contact(contacts: Dict[str, Dict[str, Any]]) -> None:
    """
    Add a new contact to the contacts dictionary.

    Prompts the user for Name, Phone, Email, Address, and Group.
    Validates all fields before adding. Prevents duplicate contact names.
    Automatically saves changes after successful addition.

    Args:
        contacts: The current contacts dictionary to add to.
    """
    print_header("Add New Contact")

    try:
        # --- Name Input & Validation ---
        name = input("Enter Name: ").strip()
        name = validate_name(name)
        if name is None:
            return

        # Check for duplicate contact name (case-insensitive)
        if name.lower() in (existing.lower() for existing in contacts):
            print(f"[ERROR] Contact '{name}' already exists. Use Update to modify.")
            return

        # --- Phone Input & Validation ---
        phone = input("Enter Phone (10-15 digits): ").strip()
        phone = validate_phone(phone)
        if phone is None:
            return

        # --- Email Input & Validation ---
        email = input("Enter Email (optional): ").strip()
        email = validate_email(email)
        if email is None:
            return

        # --- Address Input ---
        address = input("Enter Address (optional): ").strip()
        if not address:
            address = "N/A"

        # --- Group Input & Validation ---
        print(f"\nAvailable Groups: {', '.join(VALID_GROUPS)}")
        group = input("Enter Group (default: Other): ").strip()
        group = validate_group(group)
        if group is None:
            return

        # --- Create Contact Entry ---
        timestamp = get_current_timestamp()

        contacts[name] = {
            "phone": phone,
            "email": email,
            "address": address,
            "group": group,
            "created_at": timestamp,
            "updated_at": timestamp,
        }

        # Save to file
        save_contacts(contacts)
        print(f"\n[SUCCESS] Contact '{name}' added successfully!")

    except (KeyboardInterrupt, EOFError):
        print("\n[INFO] Operation cancelled by user.")
    except Exception as error:
        print(f"[ERROR] An unexpected error occurred: {error}")


def search_contact(contacts: Dict[str, Dict[str, Any]]) -> Optional[List[str]]:
    """
    Search for contacts by name (case-insensitive, partial match).

    Allows the user to enter a search term and finds all contacts
    whose names contain the search term.

    Args:
        contacts: The contacts dictionary to search within.

    Returns:
        A list of matching contact names if found, None otherwise.
    """
    print_header("Search Contact")

    try:
        if not contacts:
            print("[INFO] No contacts available. Add contacts first.")
            return None

        search_term = input("Enter name to search (partial search allowed): ").strip().lower()

        if not search_term:
            print("[ERROR] Search term cannot be empty.")
            return None

        # Case-insensitive partial search
        matching_names = [
            name for name in contacts
            if search_term in name.lower()
        ]

        if not matching_names:
            print(f"[INFO] No contacts found matching '{search_term}'.")
            return None

        # Display results
        print(f"\nFound {len(matching_names)} contact(s):\n")
        print_divider("-", 60)

        for i, name in enumerate(matching_names, start=1):
            contact = contacts[name]
            print(f"{i}. {name}")
            print(f"   Phone    : {contact['phone']}")
            print(f"   Email    : {contact['email']}")
            print(f"   Address  : {contact['address']}")
            print(f"   Group    : {contact['group']}")
            print(f"   Created  : {contact['created_at']}")
            print(f"   Updated  : {contact['updated_at']}")
            print_divider("-", 60)

        return matching_names

    except (KeyboardInterrupt, EOFError):
        print("\n[INFO] Operation cancelled by user.")
        return None
    except Exception as error:
        print(f"[ERROR] An unexpected error occurred: {error}")
        return None


def update_contact(contacts: Dict[str, Dict[str, Any]]) -> None:
    """
    Update an existing contact's details.

    Searches for the contact first, then allows updating Phone,
    Email, Address, and Group. The updated_at timestamp is refreshed.
    Automatically saves changes.

    Args:
        contacts: The current contacts dictionary.
    """
    print_header("Update Contact")

    try:
        if not contacts:
            print("[INFO] No contacts available to update.")
            return

        # Search for the contact
        matching_names = search_contact(contacts)

        if matching_names is None:
            return

        if len(matching_names) == 1:
            selected_name = matching_names[0]
        else:
            # Let user select from multiple matches
            try:
                choice = int(input(f"\nEnter the number of the contact to update (1-{len(matching_names)}): "))
                if choice < 1 or choice > len(matching_names):
                    print("[ERROR] Invalid selection.")
                    return
                selected_name = matching_names[choice - 1]
            except ValueError:
                print("[ERROR] Please enter a valid number.")
                return

        contact = contacts[selected_name]
        print(f"\nUpdating contact: {selected_name}")
        print_divider("-", 40)

        # --- Update Phone ---
        print(f"Current Phone: {contact['phone']}")
        new_phone = input("New Phone (press Enter to keep current): ").strip()
        if new_phone:
            phone = validate_phone(new_phone)
            if phone is None:
                return
            contact["phone"] = phone

        # --- Update Email ---
        print(f"Current Email: {contact['email']}")
        new_email = input("New Email (press Enter to keep current): ").strip()
        if new_email:
            email = validate_email(new_email)
            if email is None:
                return
            contact["email"] = email

        # --- Update Address ---
        print(f"Current Address: {contact['address']}")
        new_address = input("New Address (press Enter to keep current): ").strip()
        if new_address:
            contact["address"] = new_address

        # --- Update Group ---
        print(f"Current Group: {contact['group']}")
        print(f"Available Groups: {', '.join(VALID_GROUPS)}")
        new_group = input("New Group (press Enter to keep current): ").strip()
        if new_group:
            group = validate_group(new_group)
            if group is None:
                return
            contact["group"] = group

        # Update the timestamp
        contact["updated_at"] = get_current_timestamp()

        # Save changes
        save_contacts(contacts)
        print(f"\n[SUCCESS] Contact '{selected_name}' updated successfully!")

    except (KeyboardInterrupt, EOFError):
        print("\n[INFO] Operation cancelled by user.")
    except Exception as error:
        print(f"[ERROR] An unexpected error occurred: {error}")


def delete_contact(contacts: Dict[str, Dict[str, Any]]) -> None:
    """
    Delete a contact from the contacts dictionary.

    Searches for the contact first, asks for confirmation,
    then removes the contact. Automatically saves changes.

    Args:
        contacts: The current contacts dictionary.
    """
    print_header("Delete Contact")

    try:
        if not contacts:
            print("[INFO] No contacts available to delete.")
            return

        # Search for the contact
        matching_names = search_contact(contacts)

        if matching_names is None:
            return

        if len(matching_names) == 1:
            selected_name = matching_names[0]
        else:
            # Let user select from multiple matches
            try:
                choice = int(input(f"\nEnter the number of the contact to delete (1-{len(matching_names)}): "))
                if choice < 1 or choice > len(matching_names):
                    print("[ERROR] Invalid selection.")
                    return
                selected_name = matching_names[choice - 1]
            except ValueError:
                print("[ERROR] Please enter a valid number.")
                return

        # Display contact details before deletion
        contact = contacts[selected_name]
        print(f"\nContact Details:")
        print(f"  Name    : {selected_name}")
        print(f"  Phone   : {contact['phone']}")
        print(f"  Email   : {contact['email']}")
        print(f"  Address : {contact['address']}")
        print(f"  Group   : {contact['group']}")

        # Confirmation prompt
        print_divider("-", 30)
        confirm = input(f"\nAre you sure you want to delete '{selected_name}'? (yes/no): ").strip().lower()

        if confirm in ("yes", "y"):
            del contacts[selected_name]
            save_contacts(contacts)
            print(f"\n[SUCCESS] Contact '{selected_name}' deleted successfully!")
        else:
            print("\n[INFO] Deletion cancelled.")

    except (KeyboardInterrupt, EOFError):
        print("\n[INFO] Operation cancelled by user.")
    except Exception as error:
        print(f"[ERROR] An unexpected error occurred: {error}")


# =============================================================================
# Display Functions
# =============================================================================

def display_contacts(contacts: Dict[str, Dict[str, Any]]) -> None:
    """
    Display all contacts in a professionally formatted table.

    Columns: Name, Phone, Email, Address, Group, Created Date, Updated Date.

    Args:
        contacts: The contacts dictionary to display.
    """
    print_header("All Contacts")

    if not contacts:
        print("[INFO] No contacts available. Add contacts first.")
        return

    # Sort contacts alphabetically by name for consistent display
    sorted_names = sorted(contacts.keys())

    # Define column widths for the table
    col_widths = {
        "name": 22,
        "phone": 16,
        "email": 28,
        "address": 22,
        "group": 12,
        "created": 22,
        "updated": 22,
    }

    # Table header
    header = (
        f"{'Name':<{col_widths['name']}}"
        f"{'Phone':<{col_widths['phone']}}"
        f"{'Email':<{col_widths['email']}}"
        f"{'Address':<{col_widths['address']}}"
        f"{'Group':<{col_widths['group']}}"
        f"{'Created':<{col_widths['created']}}"
        f"{'Updated':<{col_widths['updated']}}"
    )

    print_divider("-", len(header))
    print(header)
    print_divider("-", len(header))

    # Table rows
    for name in sorted_names:
        contact = contacts[name]
        row = (
            f"{name[:col_widths['name']-1]:<{col_widths['name']}}"
            f"{contact['phone']:<{col_widths['phone']}}"
            f"{contact['email'][:col_widths['email']-1]:<{col_widths['email']}}"
            f"{contact['address'][:col_widths['address']-1]:<{col_widths['address']}}"
            f"{contact['group']:<{col_widths['group']}}"
            f"{contact['created_at']:<{col_widths['created']}}"
            f"{contact['updated_at']:<{col_widths['updated']}}"
        )
        print(row)

    print_divider("-", len(header))
    print(f"\nTotal Contacts: {len(contacts)}")


# =============================================================================
# CSV Export Function
# =============================================================================

def export_csv(contacts: Dict[str, Dict[str, Any]]) -> None:
    """
    Export all contacts to a CSV file (contacts_export.csv).

    The CSV includes headers: Name, Phone, Email, Address, Group,
    Created Date, Updated Date.

    Args:
        contacts: The contacts dictionary to export.
    """
    print_header("Export Contacts to CSV")

    try:
        if not contacts:
            print("[INFO] No contacts available to export.")
            return

        # Define CSV column headers
        fieldnames = ["Name", "Phone", "Email", "Address", "Group",
                      "Created Date", "Updated Date"]

        with open(CSV_FILE, "w", newline="", encoding="utf-8") as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

            # Write header row
            writer.writeheader()

            # Write each contact as a CSV row
            for name, contact in contacts.items():
                writer.writerow({
                    "Name": name,
                    "Phone": contact["phone"],
                    "Email": contact["email"],
                    "Address": contact["address"],
                    "Group": contact["group"],
                    "Created Date": contact["created_at"],
                    "Updated Date": contact["updated_at"],
                })

        print(f"[SUCCESS] Contacts exported to '{CSV_FILE}' successfully!")
        print(f"[INFO] Total contacts exported: {len(contacts)}")

    except (IOError, PermissionError) as error:
        print(f"[ERROR] Failed to export CSV: {error}")
    except Exception as error:
        print(f"[ERROR] An unexpected error occurred: {error}")


# =============================================================================
# Statistics Function
# =============================================================================

def contact_statistics(contacts: Dict[str, Dict[str, Any]]) -> None:
    """
    Display statistics about the contact list.

    Shows:
    - Total number of contacts
    - Count per group (Friends, Family, Work, Other)
    - Recently updated contacts (last 5)

    Args:
        contacts: The contacts dictionary to analyze.
    """
    print_header("Contact Statistics")

    if not contacts:
        print("[INFO] No contacts available.")
        return

    try:
        # --- Total Contacts ---
        total = len(contacts)
        print(f"📊 Total Contacts      : {total}")

        # --- Group-wise Counts ---
        print_divider("-", 40)

        group_counts = {"Friends": 0, "Family": 0, "Work": 0, "Other": 0}

        for contact in contacts.values():
            group = contact.get("group", "Other")
            if group in group_counts:
                group_counts[group] += 1
            else:
                group_counts["Other"] += 1

        print("📁 Contacts by Group:")
        for group, count in group_counts.items():
            bar = "█" * count + "░" * max(0, (max(group_counts.values()) - count)) if max(group_counts.values()) > 0 else ""
            print(f"   {group:<10} : {count:>3}  {bar}")

        # --- Recently Updated Contacts ---
        print_divider("-", 40)
        print("🕐 Recently Updated Contacts (Last 5):")

        # Sort contacts by updated_at in descending order
        sorted_contacts = sorted(
            contacts.items(),
            key=lambda item: item[1].get("updated_at", ""),
            reverse=True
        )

        for i, (name, contact) in enumerate(sorted_contacts[:5], start=1):
            print(f"   {i}. {name:<25} | Updated: {contact.get('updated_at', 'N/A')}")

        print_divider("-", 40)

    except Exception as error:
        print(f"[ERROR] Failed to compute statistics: {error}")


# =============================================================================
# Main Menu & Program Loop
# =============================================================================

def display_menu() -> None:
    """
    Display the main menu options in a styled format.
    """
    print("\n" + "=" * 50)
    print("         CONTACT MANAGEMENT SYSTEM")
    print("=" * 50)
    print()

    for key, option in MENU_OPTIONS.items():
        print(f"   {key}. {option}")

    print()
    print_divider("-", 50)


def main() -> None:
    """
    Main entry point for the Contact Management System.

    Initializes the contacts dictionary from the JSON file,
    then runs an infinite menu-driven loop until the user
    chooses to exit.
    """
    # Load existing contacts from file
    contacts = load_contacts()

    while True:
        try:
            display_menu()

            choice = input("Enter your choice (1-8): ").strip()

            if not choice.isdigit():
                print("[ERROR] Please enter a valid number (1-8).")
                input("\nPress Enter to continue...")
                continue

            choice = int(choice)

            if choice == 1:
                add_contact(contacts)

            elif choice == 2:
                search_contact(contacts)

            elif choice == 3:
                update_contact(contacts)

            elif choice == 4:
                delete_contact(contacts)

            elif choice == 5:
                display_contacts(contacts)

            elif choice == 6:
                export_csv(contacts)

            elif choice == 7:
                contact_statistics(contacts)

            elif choice == 8:
                print_header("Exiting...")
                print("Thank you for using the Contact Management System!")
                print("Have a great day! 👋\n")
                break

            else:
                print("[ERROR] Invalid choice. Please select a number between 1 and 8.")

            # Pause before showing menu again (except on exit)
            if choice != 8:
                input("\nPress Enter to continue...")
                clear_screen()

        except (KeyboardInterrupt, EOFError):
            print("\n\n[INFO] Exiting the application. Goodbye!")
            break
        except Exception as error:
            print(f"[ERROR] An unexpected error occurred: {error}")
            input("\nPress Enter to continue...")


# =============================================================================
# Entry Point
# =============================================================================
if __name__ == "__main__":
    main()

