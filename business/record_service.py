"""
CST8002 Programming Language Research Project
Practical Project Part 4

Author: Anyi Ding
Professor: Stanley Pieda
Due Date: April 12th, 2026

This module contains the Business Layer for the program.
It manages the in-memory list of records and provides
CRUD operations.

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

from model.oystercatcher_record import OystercatcherRecord
from persistence.data_access import load_records, save_records


"""
Constants used in the business layer.

DATA_FILE_NAME:
    Relative path to the CSV dataset file.

MAX_RECORDS:
    Maximum number of records that can be loaded.
"""
DATA_FILE_NAME = ("data/pacific_rim_npr_coastalmarine_black_oystercatcher"
                  "_population_nesting_counts_2008-2017_data.csv")
MAX_RECORDS = 100


class RecordService:
    """
    This class manages the in-memory list of oystercatcher records.

    It contains methods to reload data, save data, and perform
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
        Save records to a new CSV file and generate a UUID filename.

        Returns:
            str: The new filename where the records were saved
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

        Only fields that are provided will be updated.
        Fields left as None will keep their current values.

        Args:
            index (int): The index of the record to edit
            visit_date (str): The new visit date
            site_identification (str): The new site identification
            species (str): The new species name
            total_black_oystercatcher_adults (int): The new adult count

        Returns:
            OystercatcherRecord: Information of the updated record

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
    
    def sort_records(self, column, descending=False):
        """
        Sort the records in the list by column name.

        Args:
            column (str): Which column to sort by
            descending (bool): True means sort from high to low

        Returns:
            int: How many records were sorted
        """
        from datetime import datetime

        if column == "visit_date":
            self.records_list = sorted(
                self.records_list,
                key=lambda r: datetime.strptime(r.get_visit_date(), "%d/%m/%Y"),
                reverse=descending
            )
        elif column == "site_identification":
            self.records_list = sorted(
                self.records_list,
                key=lambda r: int(r.get_site_identification()),
                reverse=descending
            )
        elif column == "species":
            self.records_list = sorted(
                self.records_list,
                key=lambda r: r.get_species(),
                reverse=descending
            )
        else:
            raise ValueError(f"Cannot sort by '{column}'.")

        return len(self.records_list)

    def filter_records(self, filters):
        """
        Filter records based on multiple columns at the same time.

        For species and site_identification, it checks
        if the value is contained in the field. For visit_date, it checks if the value is contained
        in the date. For total_black_oystercatcher_adults, it
        checks if the field is greater than or equal to the value.

        Args:
            filters (dict): A dictionary where keys are column names
                and values are the filter values entered by the user

        Returns:
            list: A list of tuples (index, record) that match filters
        """
        results = []

        for index in range(len(self.records_list)):
            record = self.records_list[index]
            match = True

            for column, value in filters.items():
                if column == "visit_date":
                    if value.lower() not in record.get_visit_date().lower():
                        match = False
                        break
                elif column == "site_identification":
                    if value.lower() not in record.get_site_identification().lower():
                        match = False
                        break
                elif column == "species":
                    if value.lower() not in record.get_species().lower():
                        match = False
                        break
                elif column == "total_black_oystercatcher_adults":
                    if record.get_total_black_oystercatcher_adults() < int(value):
                        match = False
                        break

            if match:
                results.append((index, record))

        return results
    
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