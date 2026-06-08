from read_grade import read_grades_from_file
from calculate_statistics import calculate_statistics
from write_results_to_file import write_results_to_file
def main():
    """Main function to run the grade statistics program."""
    print("Welcome to Grade Statistics Program")
    input_filename = "grades.txt"
    output_filename = "results.txt"

    grades = read_grades_from_file(input_filename)
    if not grades:
        print("No valid grades to process.")
        return

    highest, lowest, average = calculate_statistics(grades)
    print(f"\nHighest: {highest:.2f}")
    print(f"Lowest: {lowest:.2f}")
    print(f"Average: {average:.2f}")

    write_results_to_file(highest, lowest, average, output_filename)


if __name__ == "__main__":
    main()