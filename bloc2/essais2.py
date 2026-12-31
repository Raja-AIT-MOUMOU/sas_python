"""
age = 18
if age >= 18:
    print("majeur")
else:
    print("mineur")


print(5 == 5, 5 != 3)
print(18 >= 18, 18 > 18)

note = 13
if note >= 14:
    print("bien")
elif note >= 10:
    print("passable")
else:
    print("non admis")

note = 13
print(note >= 0 and note <= 20)
print(note < 0 or note > 20)


print(17 >= 18)
print(18 >= 18)
print(19 >= 18)
"""
n = int(input("Entrez un nombre : "))
if n % 2 == 0 :
    print(f"{n} est paire")
else :
    print(f"{n} est impair")


note = int(input("Entrez un nombre :"))
if note >= 10 :
    print("passable")
elif note >= 14:
    print("Bien")
else:
    print("non admis")

note = 13
print( note >= 0 and note <=20 )
print(note < 0 or note > 20 )

