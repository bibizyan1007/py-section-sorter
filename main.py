print("Привіт! Це програма для сортування назв розділів :)")
while True:
    x = input("Введіть кількість розділів (до 20): ")
    if not x.isdigit():
        print("Помилка! Треба ввести ціле число без букв або ком.")
        continue
    n = int(x)
    if n <= 0:
        print("Помилка! Число не може бути від'ємним або нулем.")
        continue
    if n > 20:
        print("Забагато! Максимум 20 розділів.")
        continue
    break
print("Оберіть метод сортування:")
print("1 - за алфавітом (A→Я)")
print("2 - у зворотньому порядку (Я→A)")
print("3 - за довжиною назв")
method = input("Ваш вибір (1, 2 або 3): ")
sections = []
for i in range(n):
    name = input("Введіть назву розділу №" + str(i+1) + ": ")
    sections.append(name)
sections = list(set(sections))
if method == "1":
    sections.sort()
elif method == "2":
    sections.sort(reverse=True)
elif method == "3":
    sections.sort(key=len)
else:
    print("Ви ввели неіснуючий метод. Буде сортування за алфавітом.")
    sections.sort()
print()
print("Ось ваші розділи після сортування:")
for s in sections:
    print("-", s)
