for i in range(1, 101, 1):
    print(i, end=" ")
    if (i== 50):
        print("\nReached 50, stopping the loop.")
        break
    else:
        print ("chicago")
for i in range(12):
    if (i==10):
        break
    print("5 x", i+1, "=", 5*(i+1))   

print("Multiplication table of 5 is completed.")  

for i in range(1, 12):
    if (i==10):
        print("Reached 10, skipping this iteration.")
        continue
    print("5 x", i, "=", 5*i)
for i in [2,3,4,6,8,0]:
    if (i%2==0):
        print(i, "is even number.")
        continue
i=0
while True:
    print (i)
    i += 1
    if(i%100==0):
        print(i, "is divisible by 100.")
        break