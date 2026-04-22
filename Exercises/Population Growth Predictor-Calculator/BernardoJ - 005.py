def predict_population():
    # Get user inputs
    initial_population = int(input("Enter the initial number of organisms: "))
    growth_rate = float(input("Enter the rate of growth (a real number > 1): "))

    g_check = False

    while g_check == False:

        if growth_rate < 1:

            growth_rate = float(input("Enter the rate of growth (a real number > 1): "))

        else:
            g_check = True

    growth_period = int(input("Enter the number of hours to achieve the rate of growth: "))
    total_hours = int(input("Enter the total hours of growth: "))
    
    # Calculate the number of growth cycles
    cycles = total_hours // growth_period
    
    # Calculate total population after all growth cycles
    final_population = initial_population * (growth_rate ** cycles)
    
    print(f"The total population after {total_hours} hours is: {int(final_population)}")

# Run the function
predict_population()
