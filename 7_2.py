spisok = [1, 123, 3, 123, 23, 103, 3, 23]
povtori = []
seen = set()

for element in spisok:
    if element in seen and element not in povtori:
        povtori.append(element)
    seen.add(element)

if povtori:
    print(f"Потворяющиеся элементы: {povtori}")
else:
    print("Потворяющихся элементов нет")