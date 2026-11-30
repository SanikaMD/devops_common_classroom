import math
import string
import time
import sys
import os
import calendar
import datetime
import random


#Square Root
num = 25

result = math.sqrt(num)

print(result)

'''math = module
sqrt() = function
25 = argument '''

#Power
print(math.pow(2, 3))

#2³ = 8

#Ceiling
print(math.ceil(7.2))

#Floor
print(math.floor(7.9))

#Factorial
print(math.factorial(5))

#Pi
print(math.pi)

#log
print(math.log(10))

#Find GCD
print(math.gcd(12, 18))

#Truncate Decimal
print(math.trunc(8.99)) #it removes the demical part 

#Hypotenuse
print(math.hypot(3, 4)) #using the pythagorean theorem

'''√(3² + 4²)
= √(9 + 16)
= √25
= 5


The math module is a built-in Python module that provides mathematical functions and constants such as sqrt(), pow(),
factorial(), ceil(), floor(), pi. To use it, we first import it using import math.

Module	              Purpose	
math	        Mathematical calculations	
random	        Random numbers and choices	
datetime	Date and time	
calendar	Display calendars	
os	        File and folder operations	
sys	        Python interpreter information	
time	        Delays and current time	

'''
#import random
print(random.randint(1, 10))
fruits = ["Apple", "Mango", "Banana"]

print(random.choice(fruits))

#import datetime
print(datetime.date.today())
today = datetime.datetime.now()

print(today)

#import calendar

print(calendar.month(2026, 7))

#import os

print(os.getcwd())
print(os.listdir())

#import sys

print(sys.version)
print(sys.argv)

#import time

print(time.time())
print("Start")

time.sleep(12)

print("End")

#import string

print(string.ascii_uppercase)

