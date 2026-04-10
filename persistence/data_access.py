"""
CST8002 Programming Language Research Project
Practical Project Part 4

Author: Anyi Ding
Professor: Stanley Pieda
Due Date: April 12th, 2026

This module contains the Persistence Layer for the program.
It handles all File-IO operations including reading from
and writing to CSV files.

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

import csv
import uuid
from model.oystercatcher_record import OystercatcherRecord


"""
Constants used in the persistence layer.

HEADER_ROW:
    The CSV header row used when writing records to a new file.
"""
HEADER_ROW = ["Visit date", "Site identification", "Species",
              "Total Black oystercatcher adults"]


def load_records(filename, max_records=100):
    """
    Read oystercatcher records from the CSV file.

    This function opens the CSV file, skips the header rows,
    and reads up to max_records records into a list.

    Args:
        filename (str): The path to the CSV file to read
        max_records (int): Maximum number of records to load

    Returns:
        list: A list of OystercatcherRecord objects

    Raises:
        FileNotFoundError: If the CSV file cannot be found
        Exception: If an error occurs while reading the file
    """
    records_list = []

    try:
        with open(filename, 'r', encoding='latin-1') as csv_file:
            csv_reader = csv.reader(csv_file)

            """
            Skip the first two rows (English and French headers)
            """
            next(csv_reader)
            next(csv_reader)

            count = 0

            """
            Loop through each row in the CSV file
            """
            for row in csv_reader:
                if count >= max_records:
                    break

                """
                Parse each field from the row
                """
                visit_date = row[0]
                site_identification = row[1]
                species = row[2]
                total_black_oystercatcher_adults = int(row[3])

                """
                Create a new record object and add to list
                """
                record = OystercatcherRecord(
                    visit_date,
                    site_identification,
                    species,
                    total_black_oystercatcher_adults
                )
                records_list.append(record)
                count = count + 1
                

    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found.")
        raise

    except Exception as error:
        print(f"Error: Failed to read the file: {error}")
        raise

    return records_list


def save_records(records_list):
    """
    Save records from memory to a new CSV file and generate a UUID filename.

    Args:
        records_list (list): The list of OystercatcherRecord objects to save

    Returns:
        str: The filename of the newly created CSV file

    Raises:
        Exception: If an error occurs while writing the file
    """

    """
    Generate a unique filename using UUID 
    """
    unique_filename = str(uuid.uuid4()) + ".csv"

    try:
        with open(unique_filename, 'w', newline='', encoding='utf-8') as csv_file:
            csv_writer = csv.writer(csv_file)

            """
            Write the header row
            """
            csv_writer.writerow(HEADER_ROW)

            """
            Write each record as a row
            """
            for record in records_list:
                csv_writer.writerow([
                    record.get_visit_date(),
                    record.get_site_identification(),
                    record.get_species(),
                    record.get_total_black_oystercatcher_adults()
                ])

    except Exception as error:
        print(f"Error: Failed to write the file: {error}")
        raise

    return unique_filename