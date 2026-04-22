island_nation = (input("Enter Island Nation: "))
population = int(input("Enter population: "))
life_expect = float(input("Enter life expectany: "))
averageAge_infection = float(input("Average age of infection: "))

BRN = life_expect / averageAge_infection
print("Base Reproduction Number: ", BRN)

HIT = 1 - (1 / BRN)
print("Herd Immunity Threshold: ", HIT)

doses_needed = HIT * population
print("Doses Requiared for",island_nation,": ", doses_needed)