from random import randint
number = randint(1, 100)
print('Угадай число от 1 до 100, пидрила')
while True:
    guess = int(input('Введи число: '))
    if number > guess:
        print('Бери больше')
    elif number < guess:
        print('Бери меньше')
    elif number == guess:
        break
print('Классный у тебя джунджурик бро')
