print("Welcome to the Momentum and Kinetic Energy Calculator!")
Mass = input("Please enter the mass of the object in kilograms: ")
Velocity = input("Please enter the velocity of the object in meters per second: ")

MassInt = float(Mass)
VelocityInt = float(Velocity)

Momentum = MassInt * VelocityInt
KineticEnergy = (.5) * MassInt * (VelocityInt**2)

print("Momentum =",Momentum,"kg m/s")
print("Kinetic Energy =",KineticEnergy,"joules")