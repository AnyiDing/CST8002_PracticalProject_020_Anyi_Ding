"""
CST8002 Programming Language Research Project
Practical Project Part 2

Author: Anyi Ding
Professor: Stanley Pieda
Due Date: February 22th, 2026

This is the main program that reads black oystercatcher data
from a CSV file and then print it.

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

import csv
from CST8002_PracticalProject_020_Anyi_Ding.model.oystercatcher_record import OystercatcherRecord


"""
Constants used in program.

STUDENT_NAME:
    My name that will showed in the output.

DATA_FILE_NAME:
    Relative path to the CSV dataset file used by the program.

RECORDS_TO_LOAD:
    Number of records to read and display.
"""
STUDENT_NAME = "Anyi Ding"
DATA_FILE_NAME = "data/pacific_rim_npr_coastalmarine_black_oystercatcher_population_nesting_counts_2008-2017_data.csv"
RECORDS_TO_LOAD = 5


def load_records_from_file(filename, max_records):
    """
    Read oystercatcher records from the CSV file provided by professor.
    
    Args:
        filename (str): The name of the CSV file to read
        max_records (int): How many records to load from the file, will 
        only read the first few lines of the file to create record objects.
    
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
            
            # Skip the first two rows (English and French headers)
            next(csv_reader)
            next(csv_reader)
            
            count = 0
            
            # Loop through each row in the CSV file
            for row in csv_reader:
                if count >= max_records:
                    break
                
                # Parse each field from the row
                visit_date = row[0]
                site_identification = row[1]
                species = row[2]
                total_black_oystercatcher_adults = int(row[3])
                
                # Create a new record object
                record = OystercatcherRecord(
                    visit_date,
                    site_identification,
                    species,
                    total_black_oystercatcher_adults
                )
                
                # Add the record to our array
                records_list.append(record)
                count = count + 1
        
        print(f"Successfully loaded {len(records_list)} records from the file.")
        
    except FileNotFoundError:
        print(f"The file '{filename}' was not found.")
        raise
        
    except Exception as error:
        print(f"failed to read the file: {error}")
        raise
    
    return records_list


def display_records(records_list):
    """
    Show all records in the list on screen.
    
    This function loops through the array of records
    and displays each one.
    
    Args:
        records_list (list): The array of OystercatcherRecord objects to display
    """
    
    for index, record in enumerate(records_list):
        print(f"\nRecord #{index + 1}:")
        record.display_record()


def main():
    """
    The main function that runs the program.
    
    This function displays the student name, loads the data,
    and shows the records on screen.
    """

    print("=" * 50)
    print(f"Student Name: {STUDENT_NAME}")
    print("=" * 50)
    
    try:
        oystercatcher_records = load_records_from_file(
            DATA_FILE_NAME,
            RECORDS_TO_LOAD
        )
        
        display_records(oystercatcher_records)

        print("\n" + "=" * 50)
        print(f"Program completed by: {STUDENT_NAME}")
        print("=" * 50)     
        
    except Exception:
        print("\nProgram ended due to an error.")


if __name__ == "__main__":
    main()
