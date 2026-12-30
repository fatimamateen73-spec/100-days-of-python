x= int(input("Enter a number: "))
#x is the variable that stores the input number from the user
match x:
    case 0:
        print("The number is zero.")
    case 1:
        print("The number is one.")
    case 2:
        print("The number is two.")
    case _ if x!= 0 and x!= 1 and x!= 2:
        print("The number is greater than two.")
    case _ if x< 0:
        print("The number is negative.")
    case _ if x> 2:
        print("The number is greater than two.")
    