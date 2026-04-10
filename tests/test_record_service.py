"""
CST8002 Programming Language Research Project
Practical Project Part 4

Author: Anyi Ding
Professor: Stanley Pieda
Due Date: April 12th, 2026

This module contains unit tests for the RecordService class
in the Business Layer. It uses Python's unittest framework
to verify that creating a new record works correctly.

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

import unittest
from business.record_service import RecordService


class TestRecordService(unittest.TestCase):
    """
    Unit tests for the RecordService class.

    Tests that creating a new record adds it to the
    in-memory list with correct field values.
    """

    def test_create_record_adds_to_list(self):
        """
        Test that creating a new record increases the list size
        and stores the correct field values.

        This test creates a RecordService, adds a new record,
        and verifies the record count and field values.

        """

        """
        Arrange: create a fresh service with no data loaded
        """
        service = RecordService()

        """
        Act: create a new record
        """
        service.create_record(
            "15/06/2020",
            "99",
            "Haematopus bachmani",
            12
        )

        """
        Assert: check that the list now has one record
        """
        self.assertEqual(service.get_record_count(), 1)

        """
        Assert: check that the record has the correct values
        """
        record = service.get_record(0)
        self.assertEqual(record.get_visit_date(), "15/06/2020")
        self.assertEqual(record.get_site_identification(), "99")
        self.assertEqual(record.get_species(), "Haematopus bachmani")
        self.assertEqual(record.get_total_black_oystercatcher_adults(), 12)

        print(f"\nUnit test passed - Program by: Anyi Ding")


if __name__ == "__main__":
    unittest.main()