import math
x1,y1 = float(input("Entrez x1: ")),float(input("Entrez y1: "))
x2,y2 = float(input("Entrez x2: ")),float(input("Entrez y2: "))
Distance = math.sqrt((x2-x1)**2+(y2-y1)**2)
print(f"la distance en ligne droite est : {Distance:.2f}")
