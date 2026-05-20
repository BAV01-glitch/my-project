import random
secret_number = random.randint(1,100)
Attempt = 0
while True:
    guess = int(input('What\'s your guess:'))
    Attempt+=1
    if guess > secret_number:
        print('Too high')
    elif guess < secret_number:
        print('Too low')
    else:
        print(f'Nice Try, You attemted {Attempt} times')
        break