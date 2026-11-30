import matplotlib.pyplot as plt  #matlab

#matplotlib=library
#pyplot=module
#plt = alias

'''
#Basic Line Plot
x = [1, 2, 3, 4, 5]
y = [10, 20, 15, 25, 30]

#plt.plot(x, y,color="blue",marker="*",markersize=10,markerfacecolor="red")
plt.xlabel("X_Axis")
plt.ylabel("Y_Axis")
plt.title("Single point line ")
plt.scatter(x,y)
#plt.grid(True)

plt.show()


#Example
months = ["Jan","Feb","Mar","Apr","May"]

sales = [15000,18000,17000,22000,25000]

plt.bar(months,sales)

plt.title("Monthly Sales")

plt.xlabel("Months")

plt.ylabel("Sales")

plt.show()


import matplotlib.pyplot as plt

math_marks = [70, 80, 90, 75]

science_marks = [65, 85, 88, 80]

students = [1,2,3,4]

plt.scatter(students, math_marks,
            color="blue",
            label="Math")

plt.scatter(students, science_marks,
            color="red",
            label="Science")

plt.legend()

plt.show()'''

#Pie
subjects = ["Python", "Java", "C++", "JavaScript"]

students = [40, 30, 20, 10]

plt.pie(students, labels=subjects)

plt.show()
