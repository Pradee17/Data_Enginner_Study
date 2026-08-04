#Python Program to print Hello, World!----------
print("Hello, World!")
print("Hello, Pradeepa ")
print("Day",1,"of Python")
print("Day",1,"of Python", sep='$')
#Custom Separators (sep='$'): Replaces the default space between print() arguments with a custom string (e.g., Day$1$of Python).'''

print("Hello, Pradeepa" \
" Welcome to Python Programming")
print("""Hello, Pradeepa
 Welcome to Python Programming""")
#Line Continuation (\): Allows you to break a long string onto the next line in your code editor without adding a line break in the actual printed output.'''

print("Hello, 'Pradeepa' Welcome to Python Programming")
print('Hello, \'Pradeepa\' Welcome to Python Programming')
#Quotes & Escaping (\'):

#You can wrap a string in double quotes ("...") to freely use single quotes ('...') inside it.

#If you wrap a string in single quotes ('...'), you must escape inner single quotes using a backslash (\').'''

#Python Variables and Data Types----------------
print("Python Variables and Data Types")

#A variable in Python is a name used to store a value. You can think of it as a label attached to a piece of data.
''' Syntax:
Variable_Name = Value
'''

name = "Pradeepa"
age = 23
Height = 5.5
is_student = False

print("Name:", name)
print("Age:", age)
print("Height:", Height)
print("Is Student:", is_student)