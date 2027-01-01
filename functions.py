def calculateGmean (a,b):
    mean = (a* b) / (a + b)
    return mean
def isgreater(a,b):
    if a > b:
        return True
    else:
        return False
def islesser(a,b):
    pass

a = 9
b = 6
gmean = calculateGmean(a,b)
print(gmean)
greater = isgreater(a,b)
print(greater)
c =8
d =4
gmean2 = calculateGmean(c,d)
print(gmean2)
greater2 = isgreater(c,d)
print(greater2)
