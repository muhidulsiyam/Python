# Loop
# for i in range(0, 10, 1):
#     print (i)
for i in range(100, -1, -2):
         print (i, end = "")
        
# while
i = 100
while i >= 0:
    print (i, end = " ")
    i -= 2

# Function
def sum (a , b):
    return a+b
print (sum (5 , 10))

def myfunc (command):
    if command == 0:
        sum = 0
        for i in range (11):
             sum += i
    return sum
    elif command == 1:
    mul = 1
    for i in range (1, 11):
        mul *= i                        
    return mul
    else:
    return "ERROR"