# ------------------------------------------------------------------------------------------ #
# Title: Assignment06
# Desc: This assignment demonstrates using functions
# with structured error handling
# Change Log: (Who, When, What)
#   RRoot,1/1/2030,Created Script Starter
#   MOsiechko, 3/1/2026, Modified Script from Starter
# ------------------------------------------------------------------------------------------ #
import json

# Define the Data Constants
MENU: str = '''
---- Course Registration Program ----
  Select from the following menu:  
    1. Register a Student for a Course.
    2. Show current data.  
    3. Save data to a file.
    4. Exit the program.
----------------------------------------- 
'''
# Define the Data Constants
# FILE_NAME: str = "Enrollments.csv"
FILE_NAME: str = "Enrollments.json"

# Define the Data Variables and constants
# student_first_name: str = ''  # Holds the first name of a student entered by the user.
# student_last_name: str = ''  # Holds the last name of a student entered by the user.
# course_name: str = ''  # Holds the name of a course entered by the user.
# student_data: dict = {}  # one row of student data
# file = None  # Holds a reference to an opened file.

students: list = []  # a table of student data
menu_choice: str = ''  # Hold the choice made by the user.


# Processing -------------------------------------------------- #
class FileProcessor:
    """
    A Collection of processing layer functions that works w/JSON files
    Changelog: (Who, When, What)
    MOsiechko, 3/01/2026, Created Class
    """

# When the program starts, read the file data into a list of lists (table)
# Extract the data from the file

    @staticmethod
    def write_data_to_file(file_name: str, student_data: list):
        """
        This function opens JSON file or creates when it doesn't exist and
        saves the contents of the file into the students 2D list of
        dictionaries using json.dump()

        :param student_data:
        :return:
        """
        file = None

        try:
            file = open(file_name, "w")
            json.dump(student_data, file, indent=2)
        except TypeError as e:
            IO.output_error_messages("Please check that the data is a valid JSON format", e)
        except Exception as e:
            IO.output_error_messages("There was a non-specific error!", e)
        finally:
            # Check if a file object exists and is still open
            if file is not None and file.closed == False:
                file.close()


def read_data_from_file(file_name: str, student_data: list):
    """
    When the program starts, the contents of the JSON file are read into
    the students 2D list of dictionaries using json.load()

    :param file_name:
    :param student_data:
    :return:
    """
    file = None

    try:
        file = open(file_name, "r")
        student_data = json.load(file)
    except FileNotFoundError as e:
        IO.output_error_messages("Text file must exist before running the script!", e)
    except Exception as e:
        IO.output_error_messages("There was a non-specific error", e)
    finally:
        # Check if a file object exists and is still open
        if file is not None and file.closed == False:
            file.close()
    return student_data


# Presentation -------------------------------------------------- #
class IO:
    """
    A Collection of presentation layer functions that manage user
    input and output

    Changelog: (Who, When, What)
    MOsiechko, 03/01/2026, Created Class
    MOsiechko, 03/01/2026, Added menu output and input functions
    MOsiechko, 03/02/2026, Added a function to display the data and
    custom error messages
    """

    @staticmethod
    def output_error_messages(message: str, error: Exception = None):
        """This function displays the custom error messages to the user

        Changelog: (Who, When, What)
        MOsiechko, 03/01/2026, Created function

        :return: None
        """
        print(message, end="\n\n")
        if error is not None:
            print("-- Technical Error Message -- ")
            print(error.__doc__, type(error), sep="\n")

    @staticmethod
    def output_menu(menu: str):
        """
        This function displays the menu of choices to the user

        ChangeLog: (Who, When, What)
        MOsiechko, 03/01/2026, Created function

        :return: None
        """

        print()  # Adding extra space to make it look nicer.
        print(menu)
        print()  # Adding extra space to make it look nicer.

    @staticmethod
    def input_menu_choice():
        """
        This function gets a menu choice from the user

        :return: string with the users choice
        """
        choice = "0"
        try:
            choice = input("Enter your menu choice number: ")
            if choice not in ("1","2","3","4"): # Note these are strings
                raise Exception("Please, choose only 1, 2, 3, or 4")
        except Exception as e:
            IO.output_error_messages(e.__str__()) #Not passing e to avoid tech message

        return choice

    @staticmethod
    def input_student_data(student_data: list):
        """
        This function gets the first name, last name, and course name
        from the user

        ChangeLog: (Who, When, What)
        MOsiechko, 03/01/2026,Created function

        :param student_data:
        :return: None
        """

        try:
            #Input the data
            student_first_name = input("Enter the student's first name: ")
            if not student_first_name.isalpha():
                raise ValueError("The first name should not contain numbers.")

            student_last_name = input("Enter the student's last name: ")
            if not student_last_name.isalpha():
                raise ValueError("The last name should not contain numbers.")

            course_name = input("Please enter the name of the course: ")
            student = {"FirstName": student_first_name,
                            "LastName": student_last_name,
                            "CourseName": course_name}
            student_data.append(student)

        except ValueError as e:
            IO.output_error_messages("That value is not the correct type of data!", e)
        except Exception as e:
            IO.output_error_messages("There was a non-specific error!", e)
        return student_data


    @staticmethod
    def output_student_courses(student_data: list):
        """
        This function displays the course name provided by the user

        ChangeLog: (Who, When, What)
        MOsiechko, 03/01/2026,Created function

        :param student_data:
        :return: None
        """
        for student in student_data:
            message = "{} {} is registered for course {}"
            print(message.format(
                student["FirstName"],
                student["LastName"],
                student["CourseName"]))


# Beginning of the main body of this script
# Calling the function
students = read_data_from_file(file_name=FILE_NAME, student_data=students)

# Repeat the following tasks
# Present and Process the data
while (True):

    #This section is calling the functions, add the class name so py knows where to find function
    IO.output_menu(menu=MENU)
    menu_choice = IO.input_menu_choice()

    # Input user data
    if menu_choice == "1":  # Get new data (and display the change)
        students = IO.input_student_data(student_data=students)
        IO.output_student_courses(student_data=students) # Added to improve user experience
        continue

    # Present the current data
    elif menu_choice == "2":
        # Process the data to create and display a custom message
        IO.output_student_courses(student_data=students)
        continue

    # Save the data to a file
    elif menu_choice == "3":
        FileProcessor.write_data_to_file(file_name=FILE_NAME, student_data=students)
        continue

    # Stop the loop
    elif menu_choice == "4":
        break  # out of the loop
    else:
        print("Please only choose option 1, 2, or 3")

print("Program Ended")
