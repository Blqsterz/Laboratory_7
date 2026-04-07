days = ("понедельник", "вторник", "среда", "четверг", "пятница", "суббота", "воскресенье")

holidays = int(input("Сколько выходных дней вы хотите? "))

if holidays > 7 or holidays < 0:
    print("Ошибка, введите число в диапазоне 0-7")
else:
    srez = len(days) - holidays
    workdays = list(days[:srez])
    weekends = list(days[srez:])

    print(f"Ваши выходные дни:{weekends} \nВаши рабочие дни:{workdays}")