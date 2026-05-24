from random import randint
number = randint(1, 100)
print('Господин, я загадал число от 1 до 100, попробуйте отгадать его')
while True:
    guess = int(input('Введите ваше число, милый человек: '))
    if number > guess:
        print('Сэр, не угадали, попробуйте больше')
    elif number < guess:
        print('Снова мимо, попробуйте меньше')
    elif number == guess:
        break
print('Дай 5, братан, вот это ты голова!')
