#Inputing the operator functions
def add(a,b):
    return(a+b)
def multiply(a,b):
    return(a*b)
def subtract(a,b):
    return(a-b)
def divide(a,b):
    if b == 0:
        return('infinity')
    return(a/b)
#For loop
while True:
    Num_1 = input('NUMBER1(or type quit):')
    if Num_1 == 'quit':
        break
    Num_2 = input('Number 2(or type quit):')
    if Num_2 == 'quit':
        break
    a  = int(Num_1)
    b = int(Num_2)
    Operator = input('What operator are you using from +,*,-,/: ')
    if Operator == '+':
        result = add(a,b)
    elif Operator == '-':
        result = subtract(a,b)
    elif Operator == '*':
        result = multiply(a,b)
    elif Operator == '/':
        result = divide(a,b)    
    else:
        result = 'Invalid'
    print(f'Your results: {result}')