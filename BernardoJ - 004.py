def population_growth ():

# Calculations
    rotations = int(time_allowed / acheive_hours)

    population_growth = 0
    more_organisms = organisms

    for rotations in range ():
            more_organisms = (organisms * growth)
        
    
    population_growth = more_organisms

    return population_growth

# Inputs
organisms = float(input("Enter the initial number of organisms: "))
growth = float(input("Enter growth rate: "))

# Check if the number entered is within the rules
g_check = False

while g_check == False:

    if growth < 1:

        growth = float(input("Enter growth rate (a real number greater than 1): "))

    else:
        g_check = True

# Back to inputs
acheive_hours = int(input("Enter the number of hours to achieve the rate of growth: "))
time_allowed = int(input("Enter the total hours of growth: "))

# Calculate and output total population
total_growth = population_growth()
print("After", time_allowed,"hours, the organism population is:",total_growth)