# -*- coding: utf-8 -*-
"""
Created on Mon Oct 19 17:08:16 2026

@author: darij
"""

# for i in range(5, 6):
#     if i % 2 == 0:
#         print(i)
        
# s = "demo loops - fruit loops"
# for index in range(len(s)):
#     if s[index] =="i" or s[index] == "u":
#         print("There is an i or u")

# for char in s:
#     if char == "i" or char =="u":
#         print("There is an i or u")

# for char in s:
#     if char in 'iu':
#         print("There is an i or u")

# an_letters = "aefhilmnorsxAEFHILMNORSX"
# word = input("I will cheer for you! Enter a word: ")
# times = int(input("Enthusiasm level (1-10): "))

# for w in word:
#     if w in an_letters:
#         #print(f'Give me an {c} : {c}') # with f-strings
#         print("Give me an " + w + ": " + w)
#     else:
#         #print(f'Give me a {c} : {c}') # with f-strings
#         print("Give me a " + w + ": " + w)
# print("What does that spell? ")
# for i in range(times):
#     print(word, "!!!")


# s = "aaaaaaaaaabcaaaa"
# seen = ""
# for char in s:
#     if char not in seen:
#         seen += char
# print(len(seen))

# guess = 0
# x = int(input("Enter an integer: "))
# while guess**2 < x:
#     guess += 1
# if guess**2 == x:
#     print("Square root of")

# guess = 0 
# neg_flag = False
# x = int(input("Enter an integer: "))
# if x < 0:
#     neg_flag = True
# while guess**2 < x:
#     guess = guess + 1
# if guess**2 == x:
#     print("Square root of", x, "is", guess)
# else:
#     print(x, "is not a perfect square")
#     if neg_flag:
#         print("Just checking ... did you mean", -x, "?")

# found = False
# secret = 100
# for i in range(1, 11):
#     if i == secret:
#         found = True
# if not found:
#     print("not found :(")
# else:
#     print("yes you found it")

cube = int(input("Enter an integer: "))
           
for guess in range(abs(cube)+1):
    if guess**3 >= abs(cube):
        break
    
if guess**3 != abs(cube):
    print(cube, "is not a perfect number")
else:
    if cube < 0:
        guess = -guess
    print("Cube root of", str(cube), "is", str(guess))





    