# Write a python script to reverse a number.
'''num = int(input('Enter a number : '))
while(num>=1):
    print(num)
    num=num-1

for i in range(num):
    num=num-1
    print(num+1)'''

# Write a python script to check whether a given number is Prime or not.

'''n = int(input('Enter a number :'))
num=0
for num in range(1,n+1):
while(num<=n):
    num=num+1

    if (num==3 or num==2 or num==5):
        print(num,"Number is Prime")
    elif(num%2 != 0 and num%3 != 0 and num%5!=0):
        print(num,'Number is prime.')
    else:
        print(num,'Not')'''

# Write a python script to print all Prime numbers under 100.

'''n = int(input('Enter a number :'))
for num in range(1,n+1):

    if (num==3 or num==2 or num==5):
        print(num,"Number is Prime")
    elif(num%2 != 0 and num%3 != 0 and num%5!=0):
        print(num,'Number is prime.')'''

# Write a python script to print all Prime numbers between two given numbers (both values inclusive).

'''a = int(input('Enter a number :'))
n = int(input('Enter a number :'))
for num in range(a,n+1):

    if (num==3 or num==2 or num==5):
        print(num,"Number is Prime")
    elif(num%2 != 0 and num%3 != 0 and num%5!=0):
        print(num,'Number is prime.')
    else:
        print(num,'Not')'''

# Write a python script to find next prime number of a given number.

'''n = int(input("Enter a number."))
num=n+1
if (num==3 or num==2 or num==5):
    print(num,"Number is Prime")
elif(num%2 != 0 and num%3 != 0 and num%5!=0):
    print(num,'Number is prime.')
else:
    print(num,'Not')'''

#  Write a python script to print first N prime numbers.
'''n = int(input("Enter a number."))
num=n+1
if (num==3 or num==2 or num==5):
    print(num,"Number is Prime")
elif(num%2 != 0 and num%3 != 0 and num%5!=0):
    print(num,'Number is prime.')
else:
    print(num,'Not')'''

# Write a python script to check whether a given pair of numbers are co-Prime numbers or not.
'''import math
a = int(input('Enter first number.'))
b = int(input('Enter Second number.'))
c = math.gcd(a,b)==1
if (c):
    print('Co-prime')
else:
    print('No')'''

#  Write a python script to print first N terms of a Fibonacci series.
# a = int(input('enter a number :'))
# s,w = 0,1
# for num in range (a):
#     print(a,end=" ")
#     s,w=w,s+w
#     if a<=0:
#         print()


# Write a python script to calculate LCM of two numbers.
num = int(input('Enter a number :'))
num2 = int(input('Enter a number :'))
if (num,num2%2,3,5,7,9,11,13,17,19==0):
    print(num,num2)