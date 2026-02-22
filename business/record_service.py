"""
CST8002 Programming Language Research Project
Practical Project Part 2

Author: Anyi Ding
Professor: Stanley Pieda
Due Date: Feb 22th, 2026

This module contains the Business Layer for the program.
It manages the in-memory list of records and provides
CRUD operations (Create, Read, Update, Delete).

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
"""

from model.oystercatcher_record import OystercatcherRecord
from persistence.data_access import load_records, save_records


"""
Constants used in the business layer.

DATA_FILE_NAME:
    Relative path to the CSV dataset file used by the program.

MAX_RECORDS:
    Maximum number of records to load from the CSV file.
"""
DATA_FILE_NAME = ("data/pacific_rim_npr_coastalmarine_black_oystercatcher"
                  "_population_nesting_counts_2008-2017_data.csv")
MAX_RECORDS = 100


class RecordService:
    """
    This class manages the in-memory list of oystercatcher records.

    It provides methods to reload data, save data, and perform
    CRUD operations on the records stored in memory.

    Attributes:
        records_list (list): The list of OystercatcherRecord objects in memory
    """

    def __init__(self):
        """
        Create a new RecordService with an empty list.
        """
        self.records_list = []

    def reload_data(self):
        """
        Reload all records from the CSV file, replacing in-memory data.

        Returns:
            int: The number of records loaded

        Raises:
            FileNotFoundError: If the CSV file cannot be found
            Exception: If an error occurs while reading the file
        """
        self.records_list = load_records(DATA_FILE_NAME, MAX_RECORDS)
        return len(self.records_list)

    def save_data(self):
        """
        Save all in-memory records to a new CSV file with a UUID filename.

        Returns:
            str: The filename of the newly created CSV file
        """
        return save_records(self.records_list)

    def get_record(self, index):
        """
        Get a single record by its index in the list.

        Args:
            index (int): The index of the record to retrieve

        Returns:
            OystercatcherRecord: The record at the given index

        Raises:
            IndexError: If the index is out of range
        """
        if index < 0 or index >= len(self.records_list):
            raise IndexError(f"Index {index} is out of range. "
                             f"Valid range: 0 to {len(self.records_list) - 1}")
        return self.records_list[index]

    def get_all_records(self):
        """
        Get all records currently stored in memory.

        Returns:
            list: The list of all OystercatcherRecord objects
        """
        return self.records_list

    def get_record_count(self):
        """
        Get the number of records currently in memory.

        Returns:
            int: The number of records in the list
        """
        return len(self.records_list)

    def create_record(self, visit_date, site_identification, species,
                      total_black_oystercatcher_adults):
        """
        Create a new record and add it to the in-memory list.

        Args:
            visit_date (str): The visit date
            site_identification (str): The site identification
            species (str): The species name
            total_black_oystercatcher_adults (int): The adult count

        Returns:
            OystercatcherRecord: The newly created record
        """
        new_record = OystercatcherRecord(
            visit_date,
            site_identification,
            species,
            total_black_oystercatcher_adults
        )
        self.records_list.append(new_record)
        return new_record

    def edit_record(self, index, visit_date=None, site_identification=None,
                    species=None, total_black_oystercatcher_adults=None):
        """
        Edit an existing record at the given index.

        Only fields that are provided (not None) will be updated.
        Fields left as None will keep their current values.

        Args:
            index (int): The index of the record to edit
            visit_date (str): The new visit date, or None to keep current
            site_identification (str): The new site identification, or None to keep current
            species (str): The new species name, or None to keep current
            total_black_oystercatcher_adults (int): The new adult count, or None to keep current

        Returns:
            OystercatcherRecord: The updated record

        Raises:
            IndexError: If the index is out of range
        """
        if index < 0 or index >= len(self.records_list):
            raise IndexError(f"Index {index} is out of range. "
                             f"Valid range: 0 to {len(self.records_list) - 1}")

        record = self.records_list[index]

        if visit_date is not None:
            record.set_visit_date(visit_date)
        if site_identification is not None:
            record.set_site_identification(site_identification)
        if species is not None:
            record.set_species(species)
        if total_black_oystercatcher_adults is not None:
            record.set_total_black_oystercatcher_adults(total_black_oystercatcher_adults)

        return record

    def delete_record(self, index):
        """
        Delete a record at the given index from the in-memory list.

        Args:
            index (int): The index of the record to delete

        Returns:
            OystercatcherRecord: The deleted record

        Raises:
            IndexError: If the index is out of range
        """
        if index < 0 or index >= len(self.records_list):
            raise IndexError(f"Index {index} is out of range. "
                             f"Valid range: 0 to {len(self.records_list) - 1}")

        return self.records_list.pop(index)