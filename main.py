from random import choice
from time import sleep
from os import system

answers = ['Бесспорно', 'Мне кажется - да', 'Пока неясно, попробуй снова',
           'Даже не думай', 'Предрешено', 'Вероятнее всего', 'Спроси позже',
           'Мой ответ - нет', 'Никаких сомнений', 'Хорошие перспективы',
           'Лучше не рассказывать', 'По моим данным - нет', 'Определённо да',
           'Знаки говорят - да', 'Сейчас нельзя предсказать',
           'Перспективы не очень хорошие', 'Можешь быть уверен в этом', 'Да',
           'Сконцентрируйся и спроси опять', 'Весьма сомнительно']

def anticopy(temp):
    anticopy2(temp)
    print()

def anticopy1(temp):
    for i in range(len(temp)):
        print(temp[i], end='')
        sleep(0.45)
    print()

def anticopy2(temp):
    for i in range(len(temp)):
        print(temp[i], end='')
        sleep(0.04)

def clrscr():
    system("clear")


clrscr()  #Очищаем экран пользователя

temp = 'Привет, Мир, я магический шар, и я знаю ответ на любой твой вопрос!'
anticopy(temp)
sleep(0.75)
temp = 'Но лишь на один вопрос не знаю ответ'
anticopy2(temp)
anticopy1('...')
temp = 'Как тебя зовут?'
anticopy(temp)

#Запрашиваем имя пользователя
name = input().title()
temp = 'Привет, ' + name + '!'
anticopy(temp)
sleep(1)

temp = 'Перейдём в секцию вопросов!'
anticopy(temp)
sleep(0.5)
temp = 'Три!'
anticopy(temp)
sleep(1)
temp = 'Два!'
anticopy(temp)
sleep(1)
temp = 'Один!'
anticopy(temp)
sleep(1)

clrscr()  #Очищаем экран пользователя


#   Секция вопросов
sleep(0.45)
temp = 'Теперь мы в ней!'
anticopy(temp)
sleep(1)
while True:
    temp = 'Задай вопрос: '
    anticopy2(temp)
    ans = input()

    temp = 'Думаю'
    anticopy2(temp)
    anticopy1('...')
    
    temp = choice(answers)
    anticopy(temp)
    sleep(0.5)

    temp = 'Хотите задать еще один вопрос? д - да, н - нет: '
    anticopy2(temp)
    again = input().strip().lower()
    while again not in ['н', 'д']:
        temp = 'Некорректный символ! Напиши да или нет по правилу, показанному выше: '
        anticopy2(temp)
        again = input().strip().lower()
    if again == 'н':
        temp = 'Возвращайся, если возникнут вопросы!'
        anticopy2(temp)
        sleep(0.5)
        break
    else:
        temp = 'NEW ANSWER'
        anticopy(temp)
        sleep(0.5)

        clrscr()  #Очищаем экран пользователя

clrscr()  #Очищаем экран пользователя после всех манипуляций
