def calculate_sign_price(material, text, color):
    base_price = 30 
    
    # Calculations
    if material.lower() == "oak":
        base_price += 15
    
    extra_letters = 0
    
    # To calculate extra characters
    # (I looked ahead in the "L11 Python - Strings" slideshow and "Python3 - Cheatsheet" to get the len() function. I understand that we haven't learned this yet in class.)
    if len(text) > 6:
        extra_letters = len(text) - 6
    
    base_price += extra_letters * 3
    
    if color.lower() == "gold":
        base_price += 12
    
    return base_price

# Input
material = input("Enter sign material (Oak or Pine): ")
text = input("Enter sign text: ")
color = input("Enter letter color (Black, White, or Gold): ")

# Calculate and output total cost
total_cost = calculate_sign_price(material, text, color)
print(f"The total cost of the sign is: ${total_cost:.2f}")