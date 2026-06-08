def write_results_to_file(highest, lowest, average, filename):
    """Write statistics results to an output file."""
    with open(filename, 'w') as output_file:
        output_file.write(f"Highest Grade: {highest:.2f}\n")
        output_file.write(f"Lowest Grade: {lowest:.2f}\n")
        output_file.write(f"Average Grade: {average:.2f}\n")
    print(f"Results successfully saved to {filename}")