spisok = [10, 203, 24, 4, 0]

user_guessing = int(input("Введите число: "))

if user_guessing in spisok:
    print (f"Элементы списка: {spisok}, Ваше число: {user_guessing} \nПоздравляю, Вы угадали число!")
else:
    print (f"Элементы списка: {spisok}, Ваше число: {user_guessing} \nНет такого числа!")
