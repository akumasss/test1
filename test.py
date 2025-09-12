# #1 задание
# # a = 10
# # b = 'hello'
# # c = '?'
# # print(a, b, c)

# #2 задание
# a = input('Как тебя зовут?')
# b = int(input('Сколько тебе лет?'))
# print(f'Привет, {a}! Тебе {b} лет.')

#3 задание
# a = int(input('Введите число:'))
# b = int(input('Введите число:'))
# c = int(input('Введите число:'))
# print(a + b + c)

#4 задание
# a = int(input('Введите число:'))
# b = int(input('Введите число:'))
# c = int(input('Введите число:'))
# if a > b and a > c:
#     print(a)
# if b > a > c:
#     print(b)
# if c > a > b:
#     print(c)

#5 задание
# a = int(input('Введите число:'))
# if a % 2 == 0:
#     print('Число четное')
# else:
#     print('Число нечетное')

#6 задание
# a = int(input('Введите число:'))
# if a > 0:
#     print('Положительное')
# if a == 0:
#     print('нулевое')
# if a < 0:
#     print('отрицательное')

#7 задание
# for i in range(1, 11):
#     print(i**2)

#8 задание
# a = input('Введите имя')
# if len(a) < 3:
#     print('Слишком короткое имя')
# else:
#     print(len(a))

#9 задание
# a = [1, 2, 3, 4, 5]
# for i in a:
#     print(sum(a))

#10 задание
# a = int(input('Введите число:'))
# b = int(input('Введите число:'))
# if a > b:
#     print(a)
# else:
#     print(b)

#11задание
# i = 1
# while i <= 20:
#     print(i)
#     i + 1


#12 задание
# a = int(input('Введите возраст:'))
# if a >= 18:
#     print('Вы можете голосовать')
# else:
#     print('Вы не можете голосовать')

#13 задание
# while True:
#     user_input = input('Ввод:')
#     print(f'Вы ввели {user_input}')
#     if user_input.lower() == 'exit':
#         print('Выходим из программы')
#         break

#14 задание
# a = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
# for i in a:
#     if i % 2 == 0:
#         continue
#     else:
#         print(i)
