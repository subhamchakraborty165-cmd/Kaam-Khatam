# """import pyjokes
# joke = pyjokes.get_joke()
# print(joke)"""

# '''import pyttsx3
# engine = pyttsx3.init();
# engine.say("""Twinkle, twinkle, little star,
# How I wonder what you are!
# Up above the world so high,
# Like a diamond in the sky.

# When the blazing sun is gone,
# When he nothing shines upon,
# Then you show your little light,
# Twinkle, twinkle, all the night.

# Then the trav'ller in the dark,
# Thanks you for your tiny spark,
# He could not see which way to go,
# If you did not twinkle so.

# In the dark blue sky you keep,
# And often thro' my curtains peep,
# For you never shut your eye,
# Till the sun is in the sky.

# 'Tis your bright and tiny spark,
# Lights the trav'ller in the dark:
# Tho' I know not what you are,
# Twinkle, twinkle, little star.""")
# engine.runAndWait()'''

# '''b = input("Enter your name: ")
# print(f"Good Afternoon {b}")'''

# a = int(input("Enter the time in minutes: "))
# b = a/60
# c = b % 1
# d = c * 60
# print(f"Your time is: {int(b)} hours and {d} minutes")

# p = int(input("Enter Principal Amount: "))
# r = int(input("Enter Annual Interest rate: "))
# t = int(input("Enter the duration: "))
# a = p * (1 + (r / 100)) ** t
# print(f"Your compound interest is: {a - p}")

# x = int(input("Enter the number: "))
# for i in range(1,x + 1):
#     if x == 0:
#         print(1)
#     else:    
#         fact *= i
# print(fact)    

# x = input("Enter the password:")
# letters = 0
# symbols = 0
# digits = 0
# for i in x:
#     if i.isdigit():
#         digits += 1
#     elif i.isalpha():
#         letters += 1
#     else:
#         symbols += 1
# print(f"letters = {letters}, special characters = {symbols}, and digits = {digits}") 

# a = int(input("Enter a number:"))
# temp = 1
# rev = 0
# while (a != 0):
#     temp = a % 10
#     rev = rev * 10 + temp
#     a //= 10
# print(rev)    

import random
a = random.randint(1, 100)
c = 0
while True:
    x = int(input("Enter a number:"))
    if x>a:
        print("Too high")
        c += 1
    elif x<a:
        print("Too low")
        c += 1
    elif x == a:
        print(f"Congratulation!!, Your score is:{c + 1}")
        break     


# import random
# choices = ["rock", "paper", "scissor"]
# while True:
#     com = random.choice(choices)
#     x = input("Enter your choice:")
#     print(com)
#     if x == com:
#         print("Draw")
#     elif ((x == "rock" and com == "paper") or (x == "paper" and com == "scissor") or (x == "scissor" and com == "rock")):
#         print("computer win!!")
#         break;
#     else:
#         print("You win")
#         break
