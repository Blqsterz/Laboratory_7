import random
my_group = ["Иванов", "Петров", "Сидоров", "Кузнецов", "Смирнов", "Попов", "Васильев", "Новиков", "Федоров", "Морозов"]
other_group = ["Лакрицын", "Мокрицын", "Алексеев", "Лебедев", "Семенов", "Егоров", "Павлов", "Козлов", "Николаев", "Иванов"]
 
team1 = random.sample(my_group, 5)
team2 = random.sample(other_group, 5)
sport_team = tuple(team1 + team2)
length = len(sport_team)


print(f"Моя группа: {my_group} \nДругая группа: {other_group} \nСпортивная команда: {sport_team} \nКоличество людей в команде: {length}")

team_sorted = tuple(sorted(sport_team))
print(f"Команда в алфавитном порядке: {team_sorted}")

ivan = "Иванов"
if ivan in sport_team:
    qolvo_ivan = sport_team.count(ivan)
    print(f"Фамилия Иванов встречается {qolvo_ivan} раз(а)")
else:
    print("Фамилия Иванов не встречается")