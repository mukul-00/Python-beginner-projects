# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#
#     def myfunc(self):
#         print(f"Hello my name is {self.name}\nI am {self.age} year old")
#
#
# name = input("Your Name: ")
# age = //nt(input("Your Age: "))
# p1 = Person(name, age)
# p1.myfunc()

from itertools import permutations

A = input().upper()
B = int(input())

for pairs in sorted(permutations(A, B)):
    print(''.join(pairs))