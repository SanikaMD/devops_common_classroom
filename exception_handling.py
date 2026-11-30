'''What is an Exception?

An exception is an error that occurs while a program is running (runtime).
If not handled, the program stops immediately.


Syntax
try:
    # Code that may cause an exception
except:
    # Code to handle the exception

    '''
try:
    num = 10
    result = num / 0
    print(result)
except:
    print("You cannot divide by zero.")

#without exception
num = 10
result = num / 0

print(result)

print("Program End")

try:
    num = 10
    result = num / 0
    print(result)
except:
    print("Division by zero is not allowed.")

print("Program End")


#invalid input
try:
    age = int(input("Enter your age: "))
    print(age)
except:
    print("Please enter only numbers.")


#Filenot found

try:
    file = open("student.txt")
except:
    print("File does not exist.")


#Multiple Exceptions
try:
    # User input
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    # Division
    result = num1 / num2
    print("Result:", result)

    # List
    numbers = [10, 20, 30]
    index = int(input("Enter index (0-2): "))
    print("Value:", numbers[index])

    # Dictionary
    student = {
        "name": "Sanika",
        "age": 25
    }

    key = input("Enter dictionary key (name/age): ")
    print("Value:", student[key])

except ValueError:
    print("Error: Please enter only numbers.")

except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")

except IndexError:
    print("Error: List index is out of range.")

except KeyError:
    print("Error: Key not found in dictionary.")

except Exception as e:
    print("Unexpected Error:", e)

else:
    print("Program executed successfully.")

finally:
    print("Thank you! Program Ended.")
