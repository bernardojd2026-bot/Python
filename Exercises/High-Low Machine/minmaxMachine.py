"""
A MACHINE THAT TELLS YOU THE LOWEST & THE HIGHEST NUMBER YOU ADDED TO THE ARRAY
JoeDB
"""

array1 = []

for o in range(5):
    array1.append(int(input('What numbers do you want to add?')))
else: 
    print("All numbers have been added!")

minVal = array1[0]

for i in array1:
    if i < minVal:
        minVal = i

maxVal = array1[0]

for m in array1:
    if i > maxVal:
        maxVal = i

print("The lowest number you added was: ", minVal)
print("The highest number you added was: ", maxVal)

