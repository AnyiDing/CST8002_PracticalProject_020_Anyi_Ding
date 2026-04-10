"""
CST8002 Programming Language Research Project
Practical Project Part 4

Author: Anyi Ding
Professor: Stanley Pieda
Due Date: April 12th, 2026

This module contains the Presentation Layer for the program.
It handles all user interactions through a console-based menu,
displaying data and collecting user input.

References:
[1] Parks Canada. (Oct 1, 2017). Black Oystercatcher Population – Pacific Rim.
    open.canada.ca. [online] Available at
    https://open.canada.ca/data/en/dataset/d87383f6-5313-430d-8416-1b6d6e377e02
    [Accessed on Dec 23, 2025]
[2] Python Software Foundation. (n.d.). csv — CSV File Reading and Writing.
    Python Documentation. [online] Available at
    https://docs.python.org/3/library/csv.html
    [Accessed on Feb 6, 2026]
[3]Python Software Foundation. (Feb 22.2026). unittest – Unit testing framework. 
    Python Documentation. [online] Available at https://docs.python.org/3/library/unittest.html 
    [Accessed on Feb 20, 2026]
[4]Python Software Foundation. (Feb 22.2026). uuid – UUID objects according to RFC 4122. 
    Python Documentation. [online] Available at https://docs.python.org/3/library/uuid.html 
    [Accessed on Feb 20, 2026]
[5] Python Software Foundation. (2026, March.12). Sorting Techniques. [online] Available 
    at: https://docs.python.org/3/howto/sorting.html [Accessed on Mar 12, 2026]
[6] Python Software Foundation. (2026, March.12). Built-in Functions – sorted(). Python Documentation. 
    [online] Available at: https://docs.python.org/3/library/functions.html#sorted [Accessed on Mar 6, 2026]
[7] Geeks For Geeks. (2025, Dec.20). Python List sort() Method. geeksforgeeks.org. [online] 
    Available at: https://www.geeksforgeeks.org/python/python-list-sort-method/ [Accessed on Mar 12, 2026]
[8] Python Software Foundation. (2026, Apri.3). Built-in Functions - filter(). Python Documentation. [online] 
Available at: https://docs.python.org/3/library/functions.html#filter [Accessed on Apr 3, 2026]
[9] GeeksforGeeks. (2026, Mar.18). filter() in Python. geeksforgeeks.org. [online] Available 
at: https://www.geeksforgeeks.org/python/filter-in-python/ [Accessed on Apr 3, 2026]
[10] GeeksforGeeks. (2025, Jul.23). Filtering Elements in List Comprehension - Python. geeksforgeeks.org. 
[online] Available at: https://www.geeksforgeeks.org/python/filtering-elements-in-list-comprehension/ [Accessed on Apr 3, 2026]
"""

from business.record_service import RecordService


"""
Constants used in the presentation layer.

STUDENT_NAME:
    My name "Anyi Ding" displayed throughout the program.

NAME_DISPLAY_INTERVAL:
    How often to display the student's name when showing many records.
"""
STUDENT_NAME = "Anyi Ding"
NAME_DISPLAY_INTERVAL = 10


def display_menu():
    """
    Display the main menu options to the user.
    """
    print("\n" + "=" * 50)
    print(f"  Program by: {STUDENT_NAME}")
    print("=" * 50)
    print("  1. Reload data from file")
    print("  2. Save data to a new CSV file")
    print("  3. Display record(s)")
    print("  4. Create a new record")
    print("  5. Edit a record")
    print("  6. Delete a record")
    print("  7. Sort records")
    print("  8. Filter records")
    print("  9. Exit")
    print("=" * 50)

def handle_reload(service):
    """
    Handle the reload data option.

    Reloads all records from the original CSV file,
    replacing any data currently in memory.

    Args:
        service (RecordService): The business layer service
    """
    try:
        count = service.reload_data()
        print(f"\nSuccessfully reloaded {count} records from file.")
    except FileNotFoundError:
        print("\nCould not reload: file not found.")
    except Exception as error:
        print(f"\nCould not reload data: {error}")

def handle_display(service):
    """
    Handle the display records option.

    Asks the user how many records to display from the
    beginning of the list. Student name is shown every 10 records.

    Args:
        service (RecordService): The business layer service
    """
    if service.get_record_count() == 0:
        print("\nNo records in memory to display.")
        return

    try:
        num = int(input(f"\nEnter number of records to display "
                        f"(1 to {service.get_record_count()}): "))

        if num < 1 or num > service.get_record_count():
            print(f"Error: Please enter a number between 1 and "
                  f"{service.get_record_count()}.")
            return

        for index in range(num):
            record = service.get_record(index)
            display_record(record, index)

            if (index + 1) % NAME_DISPLAY_INTERVAL == 0:
                print(f"\n  --- Program by: {STUDENT_NAME} ---")

        print(f"\nDisplayed {num} records.")

    except ValueError:
        print("Error: Please enter a valid number.")

def handle_save(service):
    """
    Handle the save data option.

    Saves all in-memory records to a new CSV file
    with a UUID-generated filename.

    Args:
        service (RecordService): The business layer service
    """
    if service.get_record_count() == 0:
        print("\nNo records in memory to save.")
        return

    try:
        filename = service.save_data()
        print(f"\nSuccessfully saved {service.get_record_count()} "
              f"records to file: {filename}")
    except Exception as error:
        print(f"\nCould not save data: {error}")

def display_record(record, index):
    """
    Display one or multiple records, .

    Args:
        record (OystercatcherRecord): The record to display
        index (int): The index number of the record
    """
    print(f"\n--- Record #{index + 1} ---")
    print(f"  Visit Date: {record.get_visit_date()}")
    print(f"  Site Identification: {record.get_site_identification()}")
    print(f"  Species: {record.get_species()}")
    print(f"  Total Black Oystercatcher Adults: "
          f"{record.get_total_black_oystercatcher_adults()}")


def handle_create(service):
    """
    Handle the create new record option.

    Collects field values from the user and creates
    a new record in the in-memory list.

    Args:
        service (RecordService): The business layer service
    """
    print("\n--- Create New Record ---")

    try:
        visit_date = input("Enter visit date (e.g. 29/05/2008): ").strip()
        site_identification = input("Enter site identification: ").strip()
        species = input("Enter species: ").strip()
        adults_input = input("Enter total black oystercatcher adults: ").strip()
        total_black_oystercatcher_adults = int(adults_input)

        new_record = service.create_record(
            visit_date,
            site_identification,
            species,
            total_black_oystercatcher_adults
        )

        print("\nNew record created successfully:")
        print(f"  {new_record}")

    except ValueError:
        print("Error: Total adults must be a whole number.")
    except Exception as error:
        print(f"Error creating record: {error}")

def handle_edit(service):
    """
    Handle the edit record option.

    Asks the user to select a record by number, then
    allows editing each field. Press Enter to keep
    the current value of a field.

    Args:
        service (RecordService): The business layer service
    """
    if service.get_record_count() == 0:
        print("\nNo records in memory to edit.")
        return

    print("\n--- Edit Record ---")

    try:
        index = int(input(f"Enter record number to edit "
                          f"(1 to {service.get_record_count()}): ")) - 1
        record = service.get_record(index)

        print("\nCurrent record values:")
        display_record(record, index)

        print("\n(Press Enter to keep current value)")

        visit_date = input(f"New visit date [{record.get_visit_date()}]: ").strip()
        site_id = input(f"New site identification "
                        f"[{record.get_site_identification()}]: ").strip()
        species = input(f"New species [{record.get_species()}]: ").strip()
        adults_input = input(f"New total adults "
                             f"[{record.get_total_black_oystercatcher_adults()}]: ").strip()

        # Only update fields that were entered
        new_visit_date = visit_date if visit_date else None
        new_site_id = site_id if site_id else None
        new_species = species if species else None
        new_adults = int(adults_input) if adults_input else None

        updated_record = service.edit_record(
            index,
            visit_date=new_visit_date,
            site_identification=new_site_id,
            species=new_species,
            total_black_oystercatcher_adults=new_adults
        )

        print("\nRecord updated successfully:")
        print(f"  {updated_record}")

    except ValueError:
        print("Error: Please enter valid values.")
    except IndexError as error:
        print(f"Error: {error}")

def handle_delete(service):
    """
    Handle the delete record option.

    Asks the user to select a record by number, confirms
    deletion, and removes the record from memory.

    Args:
        service (RecordService): The business layer service
    """
    if service.get_record_count() == 0:
        print("\nNo records in memory to delete.")
        return

    print("\n--- Delete Record ---")

    try:
        index = int(input(f"Enter record number to delete "
                          f"(1 to {service.get_record_count()}): ")) - 1
        record = service.get_record(index)

        print("\nRecord to delete:")
        display_record(record, index)

        confirm = input("\nAre you sure you want to delete? (y/n): ").strip().lower()

        if confirm == 'y':
            deleted = service.delete_record(index)
            print(f"\nRecord deleted successfully.")
            print(f"Records remaining: {service.get_record_count()}")
        else:
            print("\nDeletion cancelled.")

    except ValueError:
        print("Error: Please enter a valid number.")
    except IndexError as error:
        print(f"Error: {error}")

def handle_sort(service):
    """
    Asks the user which column they want to sort by and the sort order.

    Args:
        service (RecordService): The business layer service
    """
    if service.get_record_count() == 0:
        print("\nNo records in memory to sort.")
        return

    print("\n=== Sort Records ===")
    print("  1. Visit Date")
    print("  2. Site Identification")
    print("  3. Species")
    print("  4. Total Black Oystercatcher Adults")

    choice = input("Choose column (1-4): ").strip()

    if choice == "1":
        column = "visit_date"
    elif choice == "2":
        column = "site_identification"
    elif choice == "3":
        column = "species"
    elif choice == "4":
        column = "total_black_oystercatcher_adults"
    else:
        print("Error: Please enter 1 to 4.")
        return

    order = input("(a)scending or (d)escending? ").strip().lower()
    descending = (order == "d")

    count = service.sort_records(column, descending)
    print(f"\nSorted {count} records by {column}.")

def handle_filter(service):
    """
    Handle the filter records option.

    Asks the user to select which columns to filter by
    and enter a value for each selected column. Then calls
    the business layer to get matching records and displays them.

    Args:
        service (RecordService): The business layer service
    """
    if service.get_record_count() == 0:
        print("\nNo records in memory to filter.")
        return

    print("\n=== Filter Records ===")
    print(f"  Program by: {STUDENT_NAME}")
    print("Select columns to filter by (enter y or n for each):")

    filters = {}

    answer = input(" Filter by Visit Date? (y/n): ").strip().lower()
    if answer == "y":
        value = input("    Enter visit date keyword: ").strip()
        if value:
            filters["visit_date"] = value

    answer = input("  Filter by Site Identification? (y/n): ").strip().lower()
    if answer == "y":
        value = input("    Enter site identification keyword: ").strip()
        if value:
            filters["site_identification"] = value

    answer = input("  Filter by Species? (y/n): ").strip().lower()
    if answer == "y":
        value = input("    Enter species keyword: ").strip()
        if value:
            filters["species"] = value

    answer = input("  Filter by Total Adults (minimum)? (y/n): ").strip().lower()
    if answer == "y":
        value = input("    Enter minimum number of adults: ").strip()
        if value:
            try:
                int(value)
                filters["total_black_oystercatcher_adults"] = value
            except ValueError:
                print("Error: Minimum adults must be a whole number.")
                return

    if len(filters) == 0:
        print("\nNo filter conditions were entered.")
        return

    results = service.filter_records(filters)

    if len(results) == 0:
        print("\nNo records matched the filter conditions.")
    else:
        print(f"\nFound {len(results)} matching record(s):")
        for index, record in results:
            display_record(record, index)

            if (results.index((index, record)) + 1) % NAME_DISPLAY_INTERVAL == 0:
                print(f"\n  --- Program by: {STUDENT_NAME} ---")

    print(f"\n  --- Program by: {STUDENT_NAME} ---")

def run():
    """
    Run the main program loop.

    Creates the business layer service, loads initial data,
    and enters the interactive menu loop until the user exits.
    """
    print("=" * 50)
    print(f"  Black Oystercatcher Data Manager")
    print(f"  Program by: {STUDENT_NAME}")
    print("=" * 50)

    service = RecordService()

    """
    Load initial data on startup
    """
    try:
        count = service.reload_data()
        print(f"\nLoaded {count} records on startup.")
    except Exception:
        print("\nWarning: Could not load initial data.")

    """
    Main menu loop
    """
    while True:
        display_menu()
        choice = input("Enter your choice (1-9): ").strip()

        if choice == "1":
            handle_reload(service)
        elif choice == "2":
            handle_save(service)
        elif choice == "3":
            handle_display(service)
        elif choice == "4":
            handle_create(service)
        elif choice == "5":
            handle_edit(service)
        elif choice == "6":
            handle_delete(service)
        elif choice == "7":
            handle_sort(service)
        elif choice == "8":
            handle_filter(service)
        elif choice == "9":
            print(f"\nProgram by: {STUDENT_NAME}")
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 9.")