# PAYROLL DEPARTMENT WAGES REPORTING TOOL #

# The file has to be in the same storage area as the code. 
# For this code, I placed the file on my flashdrive, outside of my Python code folder. 
# I will include a screenshot in the assignment submission.

def generate_payroll_report(filename):
    # Open the file and read its contents
    with open(filename, 'r') as file:
        # Print the header
        print(f"{'Name':<15} {'Hours':>5} {'Total Pay':>10}")
        print("-" * 32)
        
        # Process each line in the file
        for line in file:
            
            last_name, hourly_wage, hours_worked = line.strip().split()
            
            
            hourly_wage = float(hourly_wage)
            hours_worked = float(hours_worked)
            
            
            total_pay = hourly_wage * hours_worked
            
            
            print(f"{last_name:<15} {hours_worked:>5} {total_pay:>10.2f}")

# Input filename from the user
filename = input("Enter the file name: ")

# Generate the payroll report
generate_payroll_report(filename)