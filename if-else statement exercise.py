import time
print(time.strftime("%H:%M:%S"))
a = int(input("Enter time in hours: "))
if a < 12:
    print("Good morning!")
elif a < 18:
    print("Good afternoon!")
else:
    print("Good evening!")

