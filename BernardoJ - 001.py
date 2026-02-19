print("Welcome to the BMI calculator!")
heavy = input("Please enter weight (pounds): ")
tall = input("Please enter height (inches): ")
tall = float(tall)
heavy = float(heavy)

kgheavy = heavy / 2.20462
mtall = tall / 39.3701

BMI = (kgheavy / (mtall**2))
print("BMI is", BMI)