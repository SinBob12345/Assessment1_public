def calculate_statistics(grades):
    """Calculate and return highest, lowest, and average grade."""
    if not grades:
        return 0, 0, 0

    highest = max(grades)
    lowest = min(grades)
    average = sum(grades) / len(grades)
    return highest, lowest, average