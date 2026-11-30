Functions
A function is a reusable block of code that performs a specific task.
It helps reduce code duplication and makes programs easier to read and maintain.

Syntax
def function_name():
    # code
============================================    
Defining Functions
Defining a function means creating a function using the def keyword.
When a function is defined, Python stores it in memory, but it does not execute until it is called.

Example
def add():
    print("Addition")

================================================
Calling Functions
Calling a function means executing the function by writing its name followed by parentheses ().

Example
def greet():
    print("Hello")

greet()
===============================================
Parameters 
A parameter is a variable written inside the parentheses of a function definition.
It receives values when the function is called.

Example
def greet(name):
    print(name)

Here, name is a parameter.

===============================================
Arguments
An argument is the actual value passed to a function when it is called.

Example
def greet(name):
    print(name)

greet("Sanika")

Here, "Sanika" is the argument.
=================================================
Return Statement
The return statement sends a value back to the place where the function was called.
It also ends the execution of the function.

Example
def add(a, b):
    return a + b

result = add(10, 20)
print(result)
================================================
Default Arguments
A default argument is a parameter that has a predefined value. If no value is passed while calling the function, the default value is used.

Example
def greet(name="Guest"):
    print(name)

greet()
greet("Sanika")
=================================================
Keyword Arguments
A keyword argument is an argument passed using the parameter name. The order of arguments does not matter.

Example
def student(name, age):
    print(name, age)

student(age=22, name="Sanika")
=================================================
Positional Argument
A positional argument is an argument passed according to the position of the parameters in the function definition.

Example
def student(name, age):
    print(name, age)

student("Sanika", 22)
===============================================
Variable-Length Arguments (*args, **kwargs)
Variable-length arguments allow a function to accept any number of arguments.

There are two types:

*args
**kwargs

1.*args allows a function to accept any number of positional arguments. These arguments are stored as a tuple.

Example
def numbers(*args):
    print(args)

numbers(10, 20, 30)

Output

(10, 20, 30)

2.**kwargs allows a function to accept any number of keyword arguments. These arguments are stored as a dictionary.

Example
def student(**kwargs):
    print(kwargs)

student(name="Sanika", age=22)

Output

{'name': 'Sanika', 'age': 22}
==============================================
Scope of Variables
Scope refers to the area of a program where a variable can be accessed.

There are two main types:

Local Scope
Global Scope

1.Local Variable
Definition

A local variable is declared inside a function and can only be accessed within that function.

Example
def test():
    x = 10
    print(x)

test()
2.Global Variable
Definition

A global variable is declared outside all functions and can be accessed throughout the program.

Example
x = 100

def test():
    print(x)

test()
===========================================================================
Recursion
Recursion is a programming technique in which a function solves a problem by calling itself.

Example
def fact(n):
    if n == 1:
        return 1

    return n * fact(n - 1)

print(fact(5))
