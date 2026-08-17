        # PROBLEM 1
tup = (10, 20, 20, 40, 50)

print(tup)
print(type(tup))
print(len(tup))


        # PROBLEM 2
tup = (10, 20, 20, 40, 50)

print(tup[1:3])
print(len(tup))


        # PROBLEM 3
number = (10, 20, 30, 40, 50)
#number[1] = 25  # number[1] = 25 gives error bcoz we cannot change tuples 
print(number)


        #PROBLEM 4
grades = ("A", "B", "A", "C", "A", "B", "D")

print(grades.count("A"))
print(grades.count("B"))
print(grades.count("D"))


        #PROBLEM 5
numbers = (10, 20, 30, 40, 20, 50)

print(numbers.index(20))

        #PROBLEM 6
t = (10,)
tt = (10)
print(type(t))   # <class> 'tuple'
print(type(tt))  # <class 'int'>

        #PROBLEM 7
num = (10, 20, 30, 40, 50, 60)

print(num[1:4])
print(num[0:4])
print(num[3:]) 


        ## MIX PROBLEM ##

students = [
    ("Aman", 85),
    ("Rahul", 92),
    ("Priya", 78),
    ("Neha", 95)
]

print(students[0])       
print(students[0][0])    
print(students[0][1])    

print(students[2][0])    
print(students[2][1])    