"""
CST8002 Programming Language Research Project
Practical Project Part 3

Author: Anyi Ding
Professor: Stanley Pieda
Due Date: March 29th, 2026

This module contains the OystercatcherRecord class for storing
black oystercatcher population data.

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
"""

class OystercatcherRecord:
    """
    This class represents a single record from the black oystercatcher dataset.

    Attributes:
        visit_date (str): The visit date
        site_identification (str): The unique identification
        species (str): The species name
        total_black_oystercatcher_adults (int): The adult count from the dataset
    """

    def __init__(self, visit_date, site_identification, species,
                 total_black_oystercatcher_adults):
        """
        Create a new OystercatcherRecord object.

        Args:
            visit_date (str): The visit date
            site_identification (str): The unique identification
            species (str): The species name
            total_black_oystercatcher_adults (int): The adult count from the dataset
        """
        self.visit_date = visit_date
        self.site_identification = site_identification
        self.species = species
        self.total_black_oystercatcher_adults = total_black_oystercatcher_adults

    def get_visit_date(self):
        """
        Get the visit date for this record.

        Returns:
            str: The visit date from the dataset
        """
        return self.visit_date

    def set_visit_date(self, visit_date):
        """
        Set the visit date for this record.

        Args:
            visit_date (str): The new visit date
        """
        self.visit_date = visit_date

    def get_site_identification(self):
        """
        Get the site identification number.

        Returns:
            str: The site identification from the dataset
        """
        return self.site_identification

    def set_site_identification(self, site_identification):
        """
        Set the site identification number.

        Args:
            site_identification (str): The new site identification
        """
        self.site_identification = site_identification

    def get_species(self):
        """
        Get the species name.

        Returns:
            str: The species name from the dataset
        """
        return self.species

    def set_species(self, species):
        """
        Set the species name.

        Args:
            species (str): The new species name
        """
        self.species = species

    def get_total_black_oystercatcher_adults(self):
        """
        Get the adult count of black oystercatchers.

        Returns:
            int: The adult count from the dataset
        """
        return self.total_black_oystercatcher_adults

    def set_total_black_oystercatcher_adults(self, total_black_oystercatcher_adults):
        """
        Set the adult count of black oystercatchers.

        Args:
            total_black_oystercatcher_adults (int): The new adult count
        """
        self.total_black_oystercatcher_adults = total_black_oystercatcher_adults

    def __str__(self):
        """
        Return a string representation of this record.

        Returns:
            str: Formatted string showing all fields of the record
        """
        return (f"Visit Date: {self.visit_date}, "
                f"Site Identification: {self.site_identification}, "
                f"Species: {self.species}, "
                f"Total Black Oystercatcher Adults: {self.total_black_oystercatcher_adults}")