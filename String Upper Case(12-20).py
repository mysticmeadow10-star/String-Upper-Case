#String Upper Case

#Write a program to create a class IOString which consists of a constructor that gives a default value to variable str1. Next up create a method that gets a string as input from the user. Create another method that will print the string in the upper case. Next up create an object and call methods to get everything implemented.

class IOSstring:
    def __init__(self):
         self.str1 = ''
         print('IOSstring Created.')

    def get_string(self):
         self.str1 = input('Enter a string:')

    def display(self):
         print(self.str1.upper())

    def __del__(self):
         print('Destucter created.')

s1 = IOSstring()
s1.get_string()
s1.display()
del s1