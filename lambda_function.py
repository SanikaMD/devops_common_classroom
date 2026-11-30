1. Variable-Length Arguments (*args)


def add(a, b):  
    return a + b


add(12,13)
add(10,20,30)  

Definition:
*args allows us to pass any number of positional arguments to a function.

Without *args

def add(a,b):
    return a+b

add(10,20) ✔
add(10,20,30) ❌

Using *args

def add(*numbers):
    print(numbers)

add(10,20)
add(10,20,30)
add(10,20,30,40)

Output

(10,20)
(10,20,30)
(10,20,30,40)

Notice : Python stores all arguments in a tuple.

Syntax
def function_name(*args):
    statements


Example:
def add(*numbers):
        total=0
        
        for i in numbers:
            total=total+i
        print("Total=  ",total)

add(10,20)
add(10,20,30)
add(10,20,30,40)     


*args accepts any number of values.
*args is used when we don't know how many positional arguments will be passed to a function. It stores all arguments inside a tuple.

2. Keyword Variable Arguments (**kwargs)

Example

student(
    name="Rahul",
    age=22,
    city="Pune"
)

Python stores them in a dictionary.

This is called **kwargs.
Syntax
def function_name(**kwargs):
    statements
Example

def employee(**data):
    for key ,value in data.items():
        print(key,":",value)


employee(
    name="Rahul",
    age=22,
    city="Pune"
)




def myFun(*args, **kwargs):
    print("Non-Keyword Arguments (*args):")
    for arg in args:
        print(arg)

    print("Keyword Arguments (**kwargs):")
    for key, value in kwargs.items():
        print(f"{key} == {value}")

myFun('Hey', 'Welcome', first='Geeks', mid='for', last='Geeks')


**kwargs accepts any number of keyword arguments and stores them inside a dictionary.

Difference between *args and **kwargs
*args	                            **kwargs
Accepts positional arguments	Accepts keyword arguments
Stores data in tuple	        Stores data in dictionary
Example: add(10,20)	        Example: student(name="Rahul")
============================================
3. Scope of Variables
Definition

Scope means

Where can we use a variable?

Python has two scopes.

Local Scope
Global Scope

Local Variable

A variable created inside a function.
It works only inside that function.

Example

def student():

    name = "Rahul"

    print(name)

student()

Output

Rahul


Global Variable

Created outside a function.
Accessible everywhere.

name = "Rahul"

def student():

    print(name)

student()

print(name)

Output

Rahul
Rahul


4. Recursion
Definition

A function calling itself is called Recursion.

Why Recursion?

Instead of writing

print(5)
print(4)
print(3)
print(2)
print(1)

We write one function.

Example
def display(n):

    if n == 0:
        return

    print(n)

    display(n-1)

display(5)

o/p:

    5
    4
    3
    2
    1


=======
n=5
Output

5
4
3
2
1

Factorial Example

5=5*4*3*2*1


def display(n):

    if n == 1:
        return 1
    else:
     return n*display(n-1)

print(display(5))

#VVVVVVVVVVVVVVVIMP
5. Lambda Function
Definition

Lambda means

A function without a name.
Also called an anonymous function.
Used when the function is very small.


Normal Function
def square(x):

    return x*x

print(square(5))

Output

25

Lambda Function
square = lambda x: x*x

print(square(5))

Output

25
Syntax
lambda arguments : expression
Example
add = lambda a,b : a+b

print(add(10,20))

Output

30
A lambda function is an anonymous function used to write short functions in a single line.

6. Nested Function
Definition

A function inside another function is called a Nested Function (or Inner Function).

Why do we need it?

Sometimes the inner function is only needed by one outer function. Keeping it inside avoids cluttering the global namespace and hides implementation details.

Syntax
def outer():

    def inner():
        pass

    inner()
Example
def outer():

    print("Welcome")

    def inner():
        print("Python Class")

    inner()

outer()

Output

Welcome
Python Class
Another Example
def calculator():

    def add():
        print(10+20)

    def sub():
        print(20-10)

    add()
    sub()

calculator()

Output

30
10

try :
check = lambda x: "Positive" if x > 0 else "Negative" if x < 0 else "Zero"
print(check(5))   
print(check(-3))  
print(check(0))


func = [lambda arg=x: arg * 10 for x in range(1, 5)]
for i in func:
    print(i())



A nested function is a function defined inside another function. It is useful when the inner function
is only required by the outer function, improving code organization

Topic	                            One-Line Definition
*args	                    Accepts any number of positional arguments and stores them in a tuple.
**kwargs	            Accepts any number of keyword arguments and stores them in a dictionary.
Scope	Defines             where a variable can be accessed in a program.
Local Variable	            Declared inside a function and accessible only within that function.
Global Variable	            Declared outside a function and accessible throughout the program.
Recursion	            A function calling itself until a base condition is met.
Lambda Function	            A small anonymous function written in a single line.
Nested Function	            A function defined inside another function, used only within the outer function.
