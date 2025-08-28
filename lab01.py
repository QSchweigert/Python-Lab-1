#import math
from math import pi, sqrt


radius = 5
area = pi * radius**2
print(area)

radius -= 2
volume = 4/3  * pi * radius**3
print(volume)

side_a = 3
side_b = 4
side_c_sq = side_a**2 + side_b**2
side_c = int(sqrt(side_c_sq))
print(side_c)

first_name = "Quinn"
last_name = "Schweigert"
name_len = len(first_name) + len(last_name)
print(name_len)

my_name = first_name +" "+ last_name
print(my_name)
my_name_uc = my_name.upper()
my_name_lc = my_name.lower()
print(my_name_uc)
print(my_name_lc)

age = 20
height = 65
weight: float = 123.0
print(type(age), type(weight), type(height))
BMI = weight/height**2 * 703
print(BMI)





