a = int(input('Enter your first digit'))
b = int(input('Enter your second digit'))
c = str(input('Enter your operator'))
if c == '+':
    print(a+b)
elif c == '-':
    print(a-b)
elif c == '*':
    print(a*b)
elif c == '/':
    print(a/b)
elif c == '%':
    print(a%b)
elif c == '**':
    print(a**b)
else:
    print('Operator is invlaid')
    