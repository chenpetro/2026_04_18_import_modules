import math
# number = -5.7
# print(math.sin(number))
# print(math.ceil(number))
# print(math.floor(number))

##################



def number_ceil(number):
    if number > 0:
        if number % 1 == 0:
            return int(number)
        else:
            return int(number) + 1
    else:
        return int(number)
    
def number_floor(number):
    if number > 0:
        return int(number)
    else:
        if number % 1 == 0:
            return int(number)
        else:
            return int(number) - 1

def input_number():
    return float(input("Enter a number: "))

def input_radius():
    return float(input("Enter the radius of the circle: "))

def circle_radius(radius):
    return math.pi * radius ** 2

input_operation = input(f"Enter the 1-3 based on what you want to do: \n 1 - ceil: \n 2 - floor: \n 3 - circle radius:\n")

if input_operation == "1": 
    input_num = input_number()
    print(f"Ceil of {input_num} is:", number_ceil(input_num))
elif input_operation == "2":
    input_num = input_number()
    print(f"Floor of {input_num} is:", number_floor(input_num))
elif input_operation == "3":
    input_radius = input_radius()
    print(f"Circle radius with {input_radius} is:", circle_radius(input_radius))