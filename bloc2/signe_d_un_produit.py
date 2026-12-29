n1 ,n2 =int(input("Premier nombre : ")),int(input("Deuxième nombre: "))
if n1 >0 and n2 > 0  or n1 < 0 and n2 < 0:
    print("Produit positif")
elif n1 < 0 or n2 < 0:
    print("Produit négatif")
else :
    print("Produit nul")
