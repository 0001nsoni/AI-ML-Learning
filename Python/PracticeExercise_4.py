# print all odd number from 1 to 20.
for i in range(1,20,2):
    print(i)
# print the table of 57.
for i in range(1,11):
    print(i*57)
# Print all multiple of 3 from 1 to 50 but skip 15 
for i in range(0,50,3):
    if i ==15:
        continue
    print(i)
# take two integers a and b as input .
# find and print the first number between 1 and 1000 that is divisible by both numbers.
a = int(input('enter first value'))
b = int(input('enter second value'))
for i in range(1,1000):
    if i%a==0 and i%b==0:
        print(i)
        break
