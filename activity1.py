 #from math import sqrt
import math
number=int(input("Enter a number :"))

if number >2:
     
     for i in range(2, int(math.sqrt(number))+1):
          if number%i ==0:
               print("It is not a prime number")
               break
     else:
        print("It is a prime number ")  

else:
    print("It is not a prime number ")