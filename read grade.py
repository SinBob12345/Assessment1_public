def read_grades_from_file(filename):
    """Read grades from a text file, one per line, return as a list of floats."""
    grades = []
    try:
        filename=input("Please enter the file name: ")
        with open(filename, 'r') as in_file:
            for line in in_file:
                grade = float(line.strip())
                grades.append(grade)
    except FileNotFoundError:
        print(f"Error: The file {filename} was not found.")
    except ValueError:
        print("Error: File contains invalid data (not a number).")
    return grades