# FILE READING MACHINE #


import statistics


def process_file(file_name):
    # List to store the valid values
    values = []
    num_missing_values = 0
    
    # Open and read the file
    with open(file_name, 'r') as file:
        for line in file:
            # Strip the line of leading/trailing spaces
            value = line.strip()
            
            if value == '-1':  # If the value is -1, count it as a missing value
                num_missing_values += 1
            else:
                # Check if the value is a valid number (not '-1')
                if value.replace('.', '', 1).isdigit() and value.count('.') <= 1:
                    values.append(float(value))
    
    # Compute statistics if there are valid values
    num_valid_values = len(values)
    if num_valid_values > 0:
        min_value = min(values)
        max_value = max(values)
        mean_value = statistics.mean(values)
    else:
        min_value = max_value = mean_value = None

    # Output the results
    print(f'Number of missing values: {num_missing_values}')
    print(f'Number of valid values: {num_valid_values}')
    print(f'Min value: {min_value}')
    print(f'Max value: {max_value}')
    print(f'Mean value: {mean_value}')

process_file('data.txt')
