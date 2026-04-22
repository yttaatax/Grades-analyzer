analyze = input("Введите оценки через пробел:")
a = analyze.split()
finish = []
five = 0

for p in a:
    num = int(p)
    finish.append(num)
    if num == 5:
        five = five +1

b = len(finish)
c = sum(finish)
d = c/b

print(f"Среднее: {d:.2f}, пятерок: {five}")